@echo off
title PGX Offline Assistant Launcher
color 0A

:MENU
cls
echo ================================
echo   🚀 PGX Offline Assistant Menu
echo ================================
echo.
echo   1. Start Internet Usage Logger
echo   2. Open Usage Dashboard
echo   3. Chat with Offline AI Assistant
echo   4. Exit
echo.
set /p choice=Enter your choice (1-4): 

if "%choice%"=="1" (
    echo Launching Internet Logger...
    python tracker\net_logger.py
    pause
    goto MENU
)
if "%choice%"=="2" (
    echo Opening Dashboard UI...
    python gui\dashboard.py
    pause
    goto MENU
)
if "%choice%"=="3" (
    echo Launching Offline Chat Assistant...
    python assistant\chat.py
    pause
    goto MENU
)
if "%choice%"=="4" (
    echo Exiting. Have a great day!
    exit
)

echo Invalid choice! Please try again.
pause
goto MENU
