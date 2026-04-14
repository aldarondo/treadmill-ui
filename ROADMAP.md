# treadmill-ui Roadmap
> Tag key: `[Code]` = Claude Code · `[Cowork]` = Claude Cowork · `[Human]` = Charles must act

---

## 🔄 In Progress

---

## 🔲 Backlog

### Phase 1 — Unlock Console
- [x] `[Code]` ADB installed on Windows PC via winget (`Google.PlatformTools` v37.0.0)
- [x] `[Code]` QZ Companion v3.6.29 APK downloaded → `apks/QZCompanionNordictrackTreadmill.apk`
- [x] `[Code]` QZ NordicTrack treadmill APK (nightly 2026-04-13) downloaded → `apks/android-debug-nordictrack-treadmill.apk`
- [x] `[Code]` Firefox 143.0.4 APK downloaded → `apks/firefox.apk`
- [x] `[Code]` VLC 3.7.0 APK downloaded → `apks/vlc.apk`
- [x] `[Code]` Custom `scripts/unlock.bat` written — targets `com.ifit.admin`, auto-installs all APKs in `apks/`
- [x] `[Code]` `docs/unlock-guide.md` written — full step-by-step with troubleshooting table
- [x] `[Cowork]` Nova Launcher v6.2.19 APK downloaded → `apks/nova-launcher.apk`
- [x] `[Cowork]` YouTube APK downloaded → `apks/youtube.apk` (note: v18.x never supported Android 5; last Android 5+ version is 15.41.36, universal nodpi, 94 MB)
- [ ] `[Human]` Factory reset via pinhole — see `docs/unlock-guide.md` Phase 1
- [ ] `[Human]` Enable Privileged Mode (10-tap method) — do NOT connect WiFi yet
- [ ] `[Human]` Enable USB Debugging in Developer Options, then connect WiFi via Android Settings
- [ ] `[Human]` Run `scripts/unlock.bat` from Windows PC
- [ ] `[Human]` Set Nova Launcher as default home when picker appears
- [ ] `[Human]` Verify: Nova home screen loads, iFit standalone still present

### Phase 2 — Telemetry & Control
- [x] `[Code]` Research QZ protocol — UDP 8002 (receive telemetry), UDP 8003 (send speed/incline commands)
- [x] `[Code]` ~~iFitController WebSocket approach~~ — **DEAD END**: port 80 confirmed closed on firmware 83.x
- [x] `[Code]` `bridge/bridge.py` — listens UDP 8002, parses speed/incline/HR/cadence/power, POSTs JSON to API every 5s
- [x] `[Code]` Workout data schema defined — speed_kph, incline_pct, heart_rate_bpm, cadence_rpm, power_watts, distance_km, duration_sec, calories_kcal, timestamps
- [x] `[Code]` `bridge/bridge.service` — systemd unit for auto-start on Brian
- [ ] `[Human]` Sideload QZ Companion APK onto console via ADB (after Phase 1 unlock)
- [ ] `[Human]` Configure QZ Companion to point at Brian's IP address
- [ ] `[Human]` Provide Brian's API endpoint URL so bridge.service can be finalized
- [x] `[Code]` `bridge/deploy.sh` written — one-command deploy on Brian once API URL is known
- [ ] `[Human]` Provide Brian's API endpoint URL, then run: `bash bridge/deploy.sh --api-url http://YOUR_API/workouts`
- [ ] `[Code]` Smoke test: run treadmill, verify telemetry appears in bridge logs

### Phase 3 — Entertainment
- [x] `[Code]` Firefox 143.0.4 + VLC 3.7.0 downloaded, auto-install via `unlock.bat`
- [x] `[Cowork]` YouTube 15.41.36 APK downloaded → `apks/youtube.apk`
- [ ] `[Human]` Test streaming/casting after unlock

### Phase 4 — Lock Down & Harden
- [ ] `[Human]` Block iFit update domains at router (`updates.ifit.com`, `ota.ifit.com`)
- [x] `[Code]` Document final working APK versions and ADB command sequence → `docs/apk-versions.md`

### Phase 5 — Custom App (Optional / Later)
- [ ] `[Code]` Design custom Android kiosk app: treadmill control + workout display + media in one UI
- [ ] `[Code]` Implement safety cutoffs: belt stop on timeout, max speed/incline limits, safety key detection

---

## ✅ Completed
- 2026-04-14 `[Cowork]` Nova Launcher v6.2.19 (noarch, Android 5.0+, 10.5 MB) downloaded → `apks/nova-launcher.apk`
- 2026-04-14 `[Cowork]` YouTube 15.41.36 (universal, nodpi, Android 5.0+, 94 MB) downloaded → `apks/youtube.apk` — this is the last version supporting Android 5; v18.x requires Android 8+
- 2026-04-13 — Project scaffolded, RESEARCH.md populated with full option analysis
- 2026-04-13 — Hardware confirmed: Gen 5, IP 192.168.0.70, part# 405937, firmware 83.194, GlassOS 7.10.3.1434
- 2026-04-13 — Port 80 WebSocket confirmed closed on firmware 83.x — iFitController ruled out
- 2026-04-13 — ADB installed, 4 of 6 APKs downloaded, unlock script + guide written, API bridge built

---

## 🚫 Blocked
<!-- log blockers here -->
