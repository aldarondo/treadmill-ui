# APK Version Log
**Confirmed working set for NordicTrack Gen 5 / GlassOS 7 — 2026-04-14**

| App | File | Version | Min Android | Architecture | Notes |
|---|---|---|---|---|---|
| QZ Companion | `QZCompanionNordictrackTreadmill.apk` | 3.6.29 | Unknown | Universal | Telemetry scraper — runs on console |
| QZ NordicTrack | `android-debug-nordictrack-treadmill.apk` | nightly 2026-04-13 | Unknown | Universal | Full QZ app for console — optional |
| Firefox | `firefox.apk` | 143.0.4 | Android 5.0+ | armeabi-v7a | Last build supporting Android 5/7 |
| VLC | `vlc.apk` | 3.7.0 | Android 4.2+ | armeabi-v7a | Local media + DLNA |
| Nova Launcher | `nova-launcher.apk` | 6.2.19 | Android 5.0+ | noarch | Replacement home screen |
| YouTube | `youtube.apk` | 15.41.36 | Android 5.0+ | universal nodpi | Last version supporting Android 5. If GlassOS 7 = Android 8+, try newer builds. |

## ADB Install Sequence (manual fallback if unlock.bat fails)

```bat
set IP=192.168.0.70
set PORT=5555

adb connect %IP%:%PORT%

:: Disable iFit lockout
adb shell pm disable-user --user 0 com.ifit.launcher
adb shell pm disable-user --user 0 com.ifit.admin

:: Install replacement launcher first so Home works immediately
adb install -r apks\nova-launcher.apk

:: Install telemetry + control
adb install -r apks\QZCompanionNordictrackTreadmill.apk

:: Install entertainment
adb install -r apks\youtube.apk
adb install -r apks\firefox.apk
adb install -r apks\vlc.apk
```
