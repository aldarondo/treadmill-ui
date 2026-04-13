@echo off
:: ============================================================
:: NordicTrack Gen 5 - Console Unlock Script
:: Firmware: 83.194 / GlassOS 7.10.3.1434
:: Admin pkg: com.ifit.admin (NOT com.ifit.eru)
:: Treadmill IP: 192.168.0.70
:: ============================================================
:: Run from the scripts/ folder after placing APKs in ../apks/
:: Requires: adb in PATH (install via Android Platform Tools)
:: ============================================================

set TREADMILL_IP=192.168.0.70
set ADB_PORT=5555
set APKS=..\apks

echo.
echo ====================================================
echo  NordicTrack Gen 5 Unlock - GlassOS 7
echo ====================================================
echo.
echo Target: %TREADMILL_IP%:%ADB_PORT%
echo.

:: Step 1 — Connect
echo [1/7] Connecting via ADB...
adb connect %TREADMILL_IP%:%ADB_PORT%
if errorlevel 1 (
    echo ERROR: Could not connect. Is USB Debugging enabled and are you on the same network?
    pause
    exit /b 1
)
echo.

:: Step 2 — Confirm device is visible
echo [2/7] Confirming device...
adb -s %TREADMILL_IP%:%ADB_PORT% shell echo "Connected OK"
if errorlevel 1 (
    echo ERROR: Device not responding. Try: adb disconnect, then re-run.
    pause
    exit /b 1
)
echo.

:: Step 3 — List iFit packages (diagnostic — helps confirm package names before disabling)
echo [3/7] Listing iFit packages on device...
adb -s %TREADMILL_IP%:%ADB_PORT% shell pm list packages ^| findstr ifit
echo.
echo Confirm you see com.ifit.launcher, com.ifit.admin, com.ifit.standalone above.
echo If you see com.ifit.eru instead of com.ifit.admin, press Ctrl+C and edit this script.
pause

:: Step 4 — Disable iFit launcher (kiosk lockout)
echo [4/7] Disabling com.ifit.launcher...
adb -s %TREADMILL_IP%:%ADB_PORT% shell pm disable-user --user 0 com.ifit.launcher
echo.

:: Step 5 — Disable iFit admin/anti-tamper watchdog
echo [5/7] Disabling com.ifit.admin...
adb -s %TREADMILL_IP%:%ADB_PORT% shell pm disable-user --user 0 com.ifit.admin
echo.

:: Step 6 — Install Nova Launcher as replacement home screen
echo [6/7] Installing Nova Launcher...
if not exist "%APKS%\nova-launcher.apk" (
    echo SKIPPED: nova-launcher.apk not found in %APKS%\
    echo Download from: https://novainstaller.com and place in apks/ folder
) else (
    adb -s %TREADMILL_IP%:%ADB_PORT% install -r "%APKS%\nova-launcher.apk"
)
echo.

:: Step 7 — Install any sideloaded entertainment APKs found in apks/
echo [7/7] Installing additional APKs from apks/ folder...
for %%f in (%APKS%\*.apk) do (
    if /i not "%%~nf"=="nova-launcher" (
        echo Installing %%~nxf ...
        adb -s %TREADMILL_IP%:%ADB_PORT% install -r "%%f"
    )
)
echo.

echo ====================================================
echo  Done. On the treadmill:
echo  1. Press Home — Nova Launcher should appear
echo  2. Set Nova as the default launcher when prompted
echo  3. iFit standalone still present for motor comms
echo ====================================================
echo.
pause
