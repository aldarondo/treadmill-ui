"""
treadmill-ui bridge
Receives telemetry from QZ Companion (UDP 8002), posts to custom API,
and can send speed/incline commands back to the treadmill (UDP 8003).

QZ Companion protocol (nordictrackifitadbtreadmill):
  - Companion → Bridge: newline-delimited log lines via UDP port 8002
      "Changed KPH X.X"
      "Changed Actual KPH X.X"
      "Changed Grade X.X"
      "HeartRateDataUpdate ... HR ..."
      "Changed RPM X.X"
      "Changed Watts X.X"
  - Bridge → Companion: semicolon-delimited on UDP port 8003
      "speed_kph;incline_percent"

Usage:
  python bridge.py [--api-url http://your-api/workouts] [--treadmill-ip 192.168.0.70]
"""

import argparse
import json
import logging
import socket
import threading
import time
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone

import requests  # pip install requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger(__name__)

LISTEN_PORT = 8002       # QZ Companion sends telemetry here
COMMAND_PORT = 8003      # QZ Companion listens for speed/incline here
POST_INTERVAL = 5.0      # seconds between API POSTs during active workout
IDLE_TIMEOUT = 30.0      # seconds of no data before considering workout paused


@dataclass
class WorkoutState:
    speed_kph: float = 0.0
    incline_pct: float = 0.0
    heart_rate: int = 0
    cadence_rpm: float = 0.0
    power_watts: float = 0.0
    distance_km: float = 0.0        # accumulated locally
    duration_sec: float = 0.0       # accumulated locally
    calories: float = 0.0           # estimated locally
    last_update: float = field(default_factory=time.time)
    workout_start: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    _last_speed_time: float = field(default_factory=time.time, repr=False)

    def is_active(self) -> bool:
        return self.speed_kph > 0.1

    def to_api_payload(self) -> dict:
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "workout_start": self.workout_start.isoformat(),
            "speed_kph": round(self.speed_kph, 2),
            "incline_pct": round(self.incline_pct, 1),
            "heart_rate_bpm": self.heart_rate,
            "cadence_rpm": round(self.cadence_rpm, 1),
            "power_watts": round(self.power_watts, 1),
            "distance_km": round(self.distance_km, 3),
            "duration_sec": round(self.duration_sec, 1),
            "calories_kcal": round(self.calories, 1),
        }


def parse_datagram(data: bytes, state: WorkoutState) -> bool:
    """Parse a UDP datagram from QZ Companion. Returns True if state changed."""
    changed = False
    now = time.time()

    for raw_line in data.decode("utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        try:
            if "Changed KPH" in line or "Changed Actual KPH" in line:
                parts = line.split()
                kph = float(parts[-1])
                if abs(kph - state.speed_kph) > 0.05:
                    # Accumulate distance for the previous speed segment
                    elapsed = now - state._last_speed_time
                    state.distance_km += state.speed_kph * (elapsed / 3600.0)
                    state.duration_sec += elapsed if state.speed_kph > 0.1 else 0
                    state._last_speed_time = now
                    state.speed_kph = kph
                    changed = True

            elif "Changed Grade" in line:
                parts = line.split()
                state.incline_pct = float(parts[-1])
                changed = True

            elif "HeartRateDataUpdate" in line:
                parts = line.split()
                # HR is at index 10 or 14 depending on message format
                for idx in (14, 10):
                    if idx < len(parts):
                        try:
                            hr = int(parts[idx])
                            if 30 <= hr <= 250:
                                state.heart_rate = hr
                                changed = True
                                break
                        except ValueError:
                            continue

            elif "Changed RPM" in line:
                parts = line.split()
                state.cadence_rpm = float(parts[-1])
                changed = True

            elif "Changed Watts" in line:
                parts = line.split()
                state.power_watts = float(parts[-1])
                changed = True

        except (ValueError, IndexError):
            log.debug("Could not parse line: %s", line)
            continue

    if changed:
        state.last_update = now
        # Rough calorie estimate: MET ~8 for running, weight 80kg
        state.calories = (state.duration_sec / 3600.0) * 8.0 * 80.0 * 3.5 / 200.0

    return changed


def post_to_api(api_url: str, state: WorkoutState) -> None:
    payload = state.to_api_payload()
    try:
        resp = requests.post(api_url, json=payload, timeout=5)
        log.info("POST %s → %d | speed=%.1f kph incline=%.1f%% hr=%d bpm dist=%.2f km",
                 api_url, resp.status_code,
                 state.speed_kph, state.incline_pct, state.heart_rate, state.distance_km)
    except requests.RequestException as e:
        log.warning("API POST failed: %s", e)


def send_command(treadmill_ip: str, speed_kph: float, incline_pct: float) -> None:
    """Send speed/incline command to QZ Companion on the treadmill."""
    msg = f"{speed_kph:.1f};{incline_pct:.1f}".encode()
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.sendto(msg, (treadmill_ip, COMMAND_PORT))
    log.info("CMD → treadmill: speed=%.1f kph incline=%.1f%%", speed_kph, incline_pct)


def api_poster_thread(api_url: str, state: WorkoutState, stop_event: threading.Event) -> None:
    """Background thread: POST telemetry to API on interval while workout is active."""
    while not stop_event.is_set():
        if state.is_active() and api_url:
            post_to_api(api_url, state)
        stop_event.wait(POST_INTERVAL)


def run(treadmill_ip: str, api_url: str) -> None:
    state = WorkoutState()
    stop_event = threading.Event()

    poster = threading.Thread(
        target=api_poster_thread,
        args=(api_url, state, stop_event),
        daemon=True,
    )
    poster.start()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", LISTEN_PORT))
    sock.settimeout(1.0)

    log.info("Bridge listening on UDP :%d | treadmill=%s | api=%s",
             LISTEN_PORT, treadmill_ip, api_url or "(none)")

    try:
        while True:
            try:
                data, addr = sock.recvfrom(65535)
                parse_datagram(data, state)
                log.debug("Datagram from %s: %s", addr, data[:120])
            except socket.timeout:
                continue
    except KeyboardInterrupt:
        log.info("Shutting down...")
        # Final POST on exit
        if api_url and state.duration_sec > 0:
            log.info("Posting final workout snapshot...")
            post_to_api(api_url, state)
    finally:
        stop_event.set()
        sock.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="NordicTrack treadmill → API bridge")
    parser.add_argument(
        "--treadmill-ip",
        default="192.168.0.70",
        help="Treadmill console IP (default: 192.168.0.70)",
    )
    parser.add_argument(
        "--api-url",
        default="",
        help="API endpoint to POST workout data to (leave blank to log only)",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging",
    )
    args = parser.parse_args()

    if args.debug:
        logging.getLogger().setLevel(logging.DEBUG)

    run(treadmill_ip=args.treadmill_ip, api_url=args.api_url)


if __name__ == "__main__":
    main()
