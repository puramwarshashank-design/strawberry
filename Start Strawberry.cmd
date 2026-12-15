@echo off
rem Opens Strawberry in its own window. Starts the background app first if it is not running
rem (tray icon near the clock + floating strawberry; right-click either for options).
cd /d "%~dp0"
start "" ".venv\Scripts\pythonw.exe" -m strawberry.strawberry_desktop --open
