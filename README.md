# treadmill-ui

> **Internal — keep private.** This repository contains home network configuration and device-specific infrastructure details. Do not make public.

Replace the proprietary iFit platform on a NordicTrack Gen 5 treadmill with open, locally-controlled software — no cloud account, no subscription, no lock-in.

## Goals
- Full treadmill control (speed, incline, start/stop) without iFit
- Workout data export to a custom API/database
- Entertainment (YouTube, streaming, casting) on the console screen

## Tech Stack
| Layer | Technology |
|---|---|
| Console OS | GlassOS 7 / Android 7–9 (NordicTrack Gen 5) |
| Console unlock | Custom ADB script (`scripts/unlock.bat`) — no root |
| On-console telemetry | QZ Companion v3.6.29 APK |
| API bridge | `bridge/bridge.py` — Python, UDP 8002 → HTTP POST |
| Entertainment | Firefox 143 / VLC 3.7 / YouTube (sideloaded APKs) |

## Architecture

```
NordicTrack Console (GlassOS 7 / Android)
  ├── iFit app (user mode — motor comms only, do not remove)
  ├── QZ Companion (reads screen metrics → UDP 8002 → home server)
  ├── Nova Launcher (replacement home screen)
  └── Firefox / VLC / YouTube (entertainment)
           │ UDP 8002 (telemetry)
           ▼
  bridge.py on home server
  - Parses speed, incline, HR, cadence, power, distance
  - POSTs JSON to custom API every 5s
  - Sends speed/incline commands back via UDP 8003
           │ HTTP POST
           ▼
  Custom API (stores workout data)
```

## Getting Started

```bash
# Phase 1: Prep APKs
# Place nova-launcher.apk and youtube.apk in apks/
# (firefox.apk, vlc.apk, QZCompanionNordictrackTreadmill.apk already present)
# See apks/README.md for sources

# Phase 2: Unlock console (see docs/unlock-guide.md for full walkthrough)
# 1. Factory reset via pinhole on console frame
# 2. Enable Privileged Mode: tap blank area 10x, wait 7s, tap 10x more
# 3. Enable USB Debugging in Android Developer Options, then connect WiFi
# 4. Run the unlock script from this PC:
scripts\unlock.bat

# Phase 3: Set up bridge on home server
cd bridge
python -m venv venv && venv/bin/pip install -r requirements.txt
python bridge.py --treadmill-ip 192.168.0.70 --api-url http://YOUR_API/workouts
```

## Key Files
- [`docs/unlock-guide.md`](docs/unlock-guide.md) — full step-by-step unlock walkthrough with troubleshooting
- [`scripts/unlock.bat`](scripts/unlock.bat) — ADB unlock script (targets `com.ifit.admin` for GlassOS 7)
- [`bridge/bridge.py`](bridge/bridge.py) — telemetry listener and API bridge
- [`apks/README.md`](apks/README.md) — APK sources and re-download commands
- [`RESEARCH.md`](RESEARCH.md) — full hardware/software analysis and option comparison

## Project Status
Active — APKs being gathered, ready for console unlock. See [ROADMAP.md](ROADMAP.md).

---
**Publisher:** Xity Software, LLC
