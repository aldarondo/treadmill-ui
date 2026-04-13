# treadmill-ui Roadmap
> Tag key: `[Code]` = Claude Code · `[Cowork]` = Claude Cowork · `[Human]` = Charles must act

---

## 🔄 In Progress
- [ ] `[Human]` Confirm firmware version — found: Gen 5, IP 192.168.0.70, part# 405937. Still need: Android version + firmware string from Settings → About

---

## 🔲 Backlog

### Phase 1 — Unlock Console
- [x] `[Code]` ADB installed on Windows PC via winget (`Google.PlatformTools` v37.0.0)
- [ ] `[Human]` Download Nova Launcher APK v6.2.19 (Android 5+ build) from APKMirror → place in `apks/nova-launcher.apk`
- [x] `[Code]` QZ Companion v3.6.29 APK downloaded to `apks/QZCompanionNordictrackTreadmill.apk`
- [x] `[Code]` QZ NordicTrack treadmill APK (nightly 2026-04-13) downloaded to `apks/android-debug-nordictrack-treadmill.apk`
- [ ] `[Human]` Download YouTube, Firefox, VLC APKs → place in `apks/`
- [ ] `[Human]` Factory reset via pinhole — see `docs/unlock-guide.md` Phase 1
- [ ] `[Human]` Enable Privileged Mode (10-tap method) — do NOT connect WiFi yet
- [ ] `[Human]` Enable USB Debugging in Developer Options, then connect WiFi via Android Settings
- [ ] `[Human]` Run `scripts/unlock.bat` from Windows PC
- [ ] `[Human]` Set Nova Launcher as default home when picker appears
- [ ] `[Human]` Verify: Nova home screen loads, iFit standalone still present

### Phase 2 — Telemetry & Control
- [x] `[Code]` Research QZ Companion — latest is v3.6.29 (Jan 2025), APK downloaded to `apks/`
- [x] `[Code]` Research QZ protocol — UDP 8002 (receive), UDP 8003 (send commands), text log format
- [x] `[Code]` ~~Explore iFitController WebSocket approach~~ — **DEAD END**: port 80 confirmed closed on firmware 83.x (tested 2026-04-13)
- [x] `[Code]` Build custom API bridge (`bridge/bridge.py`) — listens UDP 8002, parses telemetry, POSTs to API
- [x] `[Code]` Define workout data schema — speed_kph, incline_pct, heart_rate_bpm, cadence_rpm, power_watts, distance_km, duration_sec, calories_kcal, timestamps
- [x] `[Code]` Write systemd service unit for bridge (`bridge/bridge.service`)
- [ ] `[Human]` Sideload QZ Companion APK onto console via ADB (after Phase 1 unlock)
- [ ] `[Human]` Configure QZ Companion to point at Brian's IP address
- [ ] `[Code]` Deploy bridge on Brian — set up venv, install deps, configure API URL, enable service
- [ ] `[Code]` Smoke test: run treadmill, verify telemetry appears in bridge logs

### Phase 3 — Entertainment
- [ ] `[Human]` Download YouTube APK — use v18.x or earlier from APKMirror (Android 5+ builds)
- [ ] `[Human]` Download Firefox APK — v143.0.4 (Android 5+ build) from APKMirror, place in `apks/`
- [ ] `[Human]` Download VLC APK — v3.7.0 from videolan.org, place in `apks/`
- [ ] `[Human]` All APKs in `apks/` auto-install when `unlock.bat` runs — no separate step needed
- [ ] `[Human]` Test AirScreen or Web Video Caster for phone → console casting

### Phase 4 — Lock Down & Harden
- [ ] `[Human]` Block iFit update domains at router to prevent re-locking
- [ ] `[Code]` Document final working APK versions and ADB command sequence

### Phase 5 — Custom App (Optional / Later)
- [ ] `[Code]` Design custom Android kiosk app: treadmill control + workout display + media in one UI
- [ ] `[Code]` Implement safety cutoffs: belt stop on timeout, max speed/incline limits, safety key detection

---

## ✅ Completed
- 2026-04-13 — Project scaffolded, RESEARCH.md populated with full option analysis

---

## 🚫 Blocked
<!-- log blockers here -->
