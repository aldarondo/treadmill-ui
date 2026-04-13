# treadmill-ui Roadmap
> Tag key: `[Code]` = Claude Code · `[Cowork]` = Claude Cowork · `[Human]` = Charles must act

---

## 🔄 In Progress
- [ ] `[Human]` Confirm firmware version — found: Gen 5, IP 192.168.0.70, part# 405937. Still need: Android version + firmware string from Settings → About

---

## 🔲 Backlog

### Phase 1 — Unlock Console
- [ ] `[Human]` Install Android Platform Tools (ADB) on Windows PC — [developer.android.com/tools/releases/platform-tools](https://developer.android.com/tools/releases/platform-tools)
- [ ] `[Human]` Download Nova Launcher APK → place in `apks/nova-launcher.apk`
- [ ] `[Human]` Download QZ Companion APK → place in `apks/qz-companion.apk`
- [ ] `[Human]` Download YouTube, Firefox, VLC APKs → place in `apks/`
- [ ] `[Human]` Factory reset via pinhole — see `docs/unlock-guide.md` Phase 1
- [ ] `[Human]` Enable Privileged Mode (10-tap method) — do NOT connect WiFi yet
- [ ] `[Human]` Enable USB Debugging in Developer Options, then connect WiFi via Android Settings
- [ ] `[Human]` Run `scripts/unlock.bat` from Windows PC
- [ ] `[Human]` Set Nova Launcher as default home when picker appears
- [ ] `[Human]` Verify: Nova home screen loads, iFit standalone still present

### Phase 2 — Telemetry & Control
- [ ] `[Code]` Research QZ Companion APK — latest compatible version for console Android version
- [ ] `[Human]` Sideload QZ Companion APK onto console via ADB
- [ ] `[Code]` Install and configure QZ (qdomyos-zwift) on home server (Brian)
- [ ] `[Code]` Verify QZ ↔ QZ Companion UDP telemetry is flowing (speed, incline, distance)
- [x] `[Code]` ~~Explore iFitController WebSocket approach~~ — **DEAD END**: port 80 confirmed closed on firmware 83.x (tested 2026-04-13)
- [ ] `[Code]` Build custom API bridge: intercept QZ UDP stream → POST to custom API endpoint
- [ ] `[Code]` Define workout data schema (speed, incline, duration, distance, heart rate, timestamps)

### Phase 3 — Entertainment
- [ ] `[Human]` Sideload YouTube APK (find compatible version for Android 7–9)
- [ ] `[Human]` Sideload Firefox or Chrome APK as browser fallback
- [ ] `[Human]` Sideload VLC for local media / DLNA streaming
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
