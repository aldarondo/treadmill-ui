# APKs

APK files are gitignored (binary size). This file documents what's needed, where it came from, and how to re-download.

---

## All APKs Present (re-download if missing)

| File | Version | Size | Source | How to re-download |
|---|---|---|---|---|
| `QZCompanionNordictrackTreadmill.apk` | 3.6.29 | 21MB | GitHub releases | `gh release download 3.6.29 --repo cagnulein/QZCompanionNordictrackTreadmill --dir apks/` |
| `android-debug-nordictrack-treadmill.apk` | nightly 2026-04-13 | 42MB | GitHub releases | `gh release download nightly-2026-04-13 --repo cagnulein/qdomyos-zwift --pattern "android-debug-nordictrack-treadmill.apk" --dir apks/` |
| `firefox.apk` | 143.0.4 armeabi-v7a | 110MB | Mozilla archive | `curl -L "https://archive.mozilla.org/pub/fenix/releases/143.0.4/android/fenix-143.0.4-android-armeabi-v7a/fenix-143.0.4.multi.android-armeabi-v7a.apk" -o apks/firefox.apk` |
| `vlc.apk` | 3.7.0 armeabi-v7a | 46MB | VideoLAN CDN | `curl -L "https://download.videolan.org/pub/videolan/vlc-android/3.7.0/VLC-Android-3.7.0-armeabi-v7a.apk" -o apks/vlc.apk` |
| `nova-launcher.apk` | 6.2.19 noarch | 11MB | APKMirror | Manual download — Android 5.0+ noarch build |
| `youtube.apk` | 15.41.36 universal nodpi | 94MB | APKMirror | Manual download — last version supporting Android 5+. Note: v18.x requires Android 8+, incompatible with GlassOS 7. |

---

## Notes
- All APKs in this folder are auto-installed when `scripts/unlock.bat` runs
- Target device: NordicTrack Gen 5, GlassOS 7, ARM processor
- YouTube 15.41.36 is old but it's the ceiling for Android 5 compatibility — if GlassOS 7 turns out to be Android 8+ underneath, try a newer YouTube build
