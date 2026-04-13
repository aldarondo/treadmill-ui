# Console Unlock Guide
**NordicTrack Gen 5 — GlassOS 7.10.3.1434 / Firmware 83.194**

---

## Before You Start — Gather These

- [ ] Windows PC on the same WiFi network as the treadmill
- [ ] Android Platform Tools (ADB) installed — [download here](https://developer.android.com/tools/releases/platform-tools)
- [ ] Nova Launcher APK in `apks/nova-launcher.apk` — [novainstaller.com](https://novainstaller.com)
- [ ] Any entertainment APKs you want placed in `apks/` (YouTube, Firefox, VLC)
- [ ] This repo cloned to the PC you'll run the script from

---

## Phase 1 — Factory Reset

> The 10-tap privileged mode trick only works during the initial iFit setup wizard.
> This wipes iFit profiles/preferences on the console only — treadmill hardware unaffected.
> Fully reversible: another factory reset returns to stock.

1. Power off the treadmill (switch on the front base, not just the screen)
2. Unplug from the wall
3. Locate the pinhole reset button on the console frame (small hole, needs a paperclip)
4. Insert the paperclip, hold it in
5. Plug back in and power on **while still holding the paperclip**
6. Hold until you see a recovery/restore message on screen (~10–15 seconds)
7. Release — the console will factory reset and reboot into the iFit setup wizard

---

## Phase 2 — Enable Privileged Mode (DO NOT connect to WiFi yet)

> If you connect to WiFi before enabling privileged mode, iFit will auto-update and may patch the trick.

When the iFit setup wizard appears:

1. **Tap a blank area of the screen 10 times rapidly**
2. **Wait exactly 7 seconds**
3. **Tap the same blank area 10 more times**
4. Watch for a toast notification: *"Privileged mode enabled"*

If a PIN is requested:
- Visit [getresponsecode.com](https://getresponsecode.com) on your phone
- Enter your model/serial info to get the bypass code

---

## Phase 3 — Enable ADB Over WiFi

Still in the iFit setup wizard / Android settings:

1. Find **Settings** → **About** (tap the Android settings gear, not iFit settings)
2. Tap **Build Number** 7 times to unlock Developer Options
3. Go back to **Settings** → **Developer Options**
4. Enable **USB Debugging**
5. Enable **ADB over network** (or **Wireless debugging** depending on Android version)
6. Now connect to WiFi from **Android Settings** (NOT from the iFit app)
7. Note the IP — should still be `192.168.0.70`

---

## Phase 4 — Run the Unlock Script

On your Windows PC:

```bat
cd C:\path\to\treadmill-ui\scripts
unlock.bat
```

The script will:
1. Connect via ADB
2. List iFit packages so you can confirm `com.ifit.admin` is present
3. Disable `com.ifit.launcher` (kiosk lockout)
4. Disable `com.ifit.admin` (anti-tamper watchdog)
5. Install Nova Launcher
6. Install any APKs in `apks/`

---

## Phase 5 — Set Nova as Default Launcher

On the treadmill:
1. Press the Android Home button
2. A launcher picker dialog should appear — select **Nova Launcher**
3. Select **Always**
4. You now have a standard Android home screen

---

## Phase 6 — Prevent Re-Locking

1. **Block iFit update domains at your router** (Eero): block `updates.ifit.com` and `ota.ifit.com`
2. When connecting to WiFi for apps, always use **Android Settings WiFi**, not the iFit app
3. `com.ifit.standalone` remains installed — do not disable it (motor comms depend on it)

---

## Troubleshooting

| Problem | Fix |
|---|---|
| 10-tap trick doesn't show toast | Try tapping faster, in a different blank area of the setup screen |
| PIN required for privileged mode | Use [getresponsecode.com](https://getresponsecode.com) |
| ADB connect fails | Confirm USB debugging is on, treadmill and PC on same WiFi subnet |
| Script shows `com.ifit.eru` not `com.ifit.admin` | Edit `unlock.bat` step 5 to use `com.ifit.eru` instead |
| Nova doesn't appear after script | Manually set default home: Settings → Apps → Default Apps → Home |
| Motor stops working after unlock | Re-enable `com.ifit.standalone`: `adb shell pm enable com.ifit.standalone` |

---

## If It All Goes Wrong

Factory reset again (same pinhole process). Console returns to stock iFit. No harm done.
