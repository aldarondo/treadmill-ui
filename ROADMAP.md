# treadmill-ui Roadmap
> Tag key: `[Code]` = Claude Code · `[Cowork]` = Claude Cowork · `[Human]` = Charles must act

---

## 🔄 In Progress
- [ ] `[Human]` Identify exact console model number and current firmware version (check Settings → About on the iFit setup screen)

---

## 🔲 Backlog

### Phase 1 — Unlock Console
- [ ] `[Human]` Factory reset via pinhole (power off → unplug → paperclip in reset hole → power on)
- [ ] `[Human]` Enable Privileged Mode: tap blank area 10×, wait 7s, tap 10× more on iFit setup screen
- [ ] `[Human]` If PIN required, get bypass code from getresponsecode.com
- [ ] `[Human]` Enable WiFi via Android Settings (NOT inside iFit app)
- [ ] `[Human]` Enable USB Debugging in Android Developer Options
- [ ] `[Code]` Set up ADB on dev machine, connect: `adb connect <treadmill-ip>:5555`
- [ ] `[Human]` Download and run NordicUnchained batch script from XDA thread (Windows PC required)
- [ ] `[Human]` Verify Nova Launcher is default home, iFit is demoted to user app

### Phase 2 — Telemetry & Control
- [ ] `[Code]` Research QZ Companion APK — latest compatible version for console Android version
- [ ] `[Human]` Sideload QZ Companion APK onto console via ADB
- [ ] `[Code]` Install and configure QZ (qdomyos-zwift) on home server (Brian)
- [ ] `[Code]` Verify QZ ↔ QZ Companion UDP telemetry is flowing (speed, incline, distance)
- [ ] `[Code]` Explore iFitController WebSocket approach as alternative/supplement — test port 80 on current firmware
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
