# treadmill-ui

## Project Purpose
Replace the proprietary iFit software on a NordicTrack Gen 5 treadmill with open, locally-controlled software for treadmill control, workout data export to a custom API, and entertainment (YouTube/streaming) on the console screen.

## Hardware
- **Console:** NordicTrack Gen 5, Android 7–9
- **Motor comms:** USB serial → `uthttpd` WebSocket server on port 80 (local network, no auth)
- **Key packages to disable:** `com.ifit.launcher`, `com.ifit.eru` or `com.ifit.admin`, `com.ifit.standalone` (keep as user app for motor comms)

## Approach
1. Unlock console via NordicUnchained (ADB, no root, reversible)
2. Install QZ Companion (on-console telemetry scraper)
3. Install entertainment APKs (YouTube, Firefox, VLC)
4. Run QZ bridge on home server to receive telemetry + control treadmill
5. Build custom API bridge to capture and store workout data

## Key Commands
```bash
# ADB connect to console (after enabling USB debugging)
adb connect <treadmill-ip>:5555

# List packages (find iFit services)
adb shell pm list packages | grep ifit

# Disable iFit launcher
adb shell pm disable-user --user 0 com.ifit.launcher

# Install APK
adb install <file.apk>
```

## Safety Rules
- Always implement belt-stop on timeout or connection loss
- Enforce max speed/incline limits in any custom control code
- Never fully remove iFit — it handles motor controller communication

## References
- [RESEARCH.md](RESEARCH.md) — full option analysis
- NordicUnchained: https://xdaforums.com/t/4390801
- QZ: https://github.com/cagnulein/qdomyos-zwift

@~/Documents/GitHub/CLAUDE.md
