# treadmill-ui

Replace the proprietary iFit platform on a NordicTrack Gen 5 treadmill with open, locally-controlled software — no cloud account, no subscription, no lock-in.

## Goals
- Full treadmill control (speed, incline, start/stop) without iFit
- Workout data export to a custom API/database
- Entertainment (YouTube, streaming, casting) on the console screen

## Tech Stack
| Layer | Technology |
|---|---|
| Console OS | Android 7–9 (NordicTrack Gen 5) |
| Console unlock | NordicUnchained (ADB, no root) |
| On-console telemetry | QZ Companion APK |
| Treadmill bridge | QZ (qdomyos-zwift) on home server |
| Direct control (alt) | iFitController WebSocket (port 80) |
| Custom API bridge | Python or Node.js (TBD) |
| Entertainment | YouTube / Firefox / VLC APKs (sideloaded) |

## Architecture

```
NordicTrack Console (Android)
  ├── iFit app (user mode, motor comms only)
  ├── QZ Companion (telemetry → UDP → local network)
  └── YouTube / Firefox / VLC (entertainment)
           │
           ▼
  QZ on home server (receives telemetry, controls speed/incline)
           │
           ▼
  Custom API (stores workout data in your DB)
```

## Getting Started

```bash
# Phase 1: Unlock console
# 1. Factory reset via pinhole
# 2. Enable Privileged Mode (10-tap method on iFit setup screen)
# 3. Connect via ADB over WiFi
# 4. Run NordicUnchained script from a Windows PC

# Phase 2: Install software
adb install QZCompanion.apk
adb install YouTube.apk

# Phase 3: Set up bridge (on home server)
# TBD — see ROADMAP.md
```

## Key Resources
- [RESEARCH.md](RESEARCH.md) — Full hardware/software analysis and option comparison
- [NordicUnchained (XDA)](https://xdaforums.com/t/nordicunchained-get-back-privileged-mode-on-nordictrack-treadmill.4390801/)
- [QZ / qdomyos-zwift](https://github.com/cagnulein/qdomyos-zwift)
- [iFitController](https://github.com/belden/iFitController)

## Project Status
Active — Phase 1 (console unlock) not yet started. See [ROADMAP.md](ROADMAP.md).

---
**Publisher:** Xity Software, LLC
