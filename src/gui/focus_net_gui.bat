@echo off
title Focus Net - Website Blocker
color 0A

:menu
cls
echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                        FOCUS NET                             ║
echo  ║                 Website Blocker & Focus Tool                 ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

REM Check current status
python focus_net.py status > temp_status.txt 2>&1
set /p status=<temp_status.txt
del temp_status.txt

REM Display status with color
if "%status%"=="🔒 Sites are currently blocked" (
    echo  🔒 STATUS: SITES ARE CURRENTLY BLOCKED
    echo  ═══════════════════════════════════════════════════════════════
    echo  You are in FOCUS MODE - Distracting websites are blocked
    echo.
    echo  [1] 🔓 UNBLOCK ALL SITES (Exit focus mode)
    echo  [2] 📊 Show blocked site lists
    echo  [3] ⏰ Block with timer
    echo  [4] 🔧 Edit configuration
    echo  [5] ❌ Exit
    echo.
    set /p choice="Enter your choice (1-5): "
    
    if "%choice%"=="1" goto unblock
    if "%choice%"=="2" goto show_lists
    if "%choice%"=="3" goto timer_menu
    if "%choice%"=="4" goto edit_config
    if "%choice%"=="5" goto exit
    goto menu
) else (
    echo  🔓 STATUS: SITES ARE NOT BLOCKED
    echo  ═══════════════════════════════════════════════════════════════
    echo  You are in NORMAL MODE - All websites are accessible
    echo.
    echo  [1] 🔒 BLOCK ALL SITES (Enter focus mode)
    echo  [2] 📊 Show available site lists
    echo  [3] ⏰ Block with timer
    echo  [4] 🔧 Edit configuration
    echo  [5] ❌ Exit
    echo.
    set /p choice="Enter your choice (1-5): "
    
    if "%choice%"=="1" goto block
    if "%choice%"=="2" goto show_lists
    if "%choice%"=="3" goto timer_menu
    if "%choice%"=="4" goto edit_config
    if "%choice%"=="5" goto exit
    goto menu
)

:block
echo.
echo  🔒 Blocking all distracting sites...
python focus_net.py
echo.
echo  ✅ Sites blocked successfully!
echo  Press any key to return to menu...
pause >nul
goto menu

:unblock
echo.
echo  🔓 Unblocking all sites...
python focus_net.py
echo.
echo  ✅ Sites unblocked successfully!
echo  Press any key to return to menu...
pause >nul
goto menu

:show_lists
cls
echo.
echo  📊 AVAILABLE SITE LISTS
echo  ═══════════════════════════════════════════════════════════════
python focus_net.py lists
echo.
echo  Press any key to return to menu...
pause >nul
goto menu

:timer_menu
cls
echo.
echo  ⏰ TIMER MENU
echo  ═══════════════════════════════════════════════════════════════
echo  [1] 25 minutes (Pomodoro)
echo  [2] 1 hour
echo  [3] 2 hours
echo  [4] 4 hours (Work session)
echo  [5] Custom duration
echo  [6] Back to main menu
echo.
set /p timer_choice="Enter your choice (1-6): "

if "%timer_choice%"=="1" (
    echo.
    echo  ⏰ Starting 25-minute focus session...
    python focus_net.py block --list all --duration 25
    echo.
    echo  ✅ Timer started! Sites will be unblocked in 25 minutes.
    echo  Press any key to return to menu...
    pause >nul
    goto menu
)
if "%timer_choice%"=="2" (
    echo.
    echo  ⏰ Starting 1-hour focus session...
    python focus_net.py block --list all --duration 60
    echo.
    echo  ✅ Timer started! Sites will be unblocked in 1 hour.
    echo  Press any key to return to menu...
    pause >nul
    goto menu
)
if "%timer_choice%"=="3" (
    echo.
    echo  ⏰ Starting 2-hour focus session...
    python focus_net.py block --list all --duration 120
    echo.
    echo  ✅ Timer started! Sites will be unblocked in 2 hours.
    echo  Press any key to return to menu...
    pause >nul
    goto menu
)
if "%timer_choice%"=="4" (
    echo.
    echo  ⏰ Starting 4-hour work session...
    python focus_net.py block --list all --duration 240
    echo.
    echo  ✅ Timer started! Sites will be unblocked in 4 hours.
    echo  Press any key to return to menu...
    pause >nul
    goto menu
)
if "%timer_choice%"=="5" (
    echo.
    set /p custom_minutes="Enter duration in minutes: "
    echo.
    echo  ⏰ Starting %custom_minutes%-minute focus session...
    python focus_net.py block --list all --duration %custom_minutes%
    echo.
    echo  ✅ Timer started! Sites will be unblocked in %custom_minutes% minutes.
    echo  Press any key to return to menu...
    pause >nul
    goto menu
)
if "%timer_choice%"=="6" goto menu
goto timer_menu

:edit_config
echo.
echo  🔧 Opening configuration file...
python focus_net.py edit
echo.
echo  Press any key to return to menu...
pause >nul
goto menu

:exit
echo.
echo  👋 Thanks for using Focus Net!
echo  Keep staying focused and productive!
echo.
pause
exit
