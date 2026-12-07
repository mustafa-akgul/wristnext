@echo off
rem WristNext: starts the server and opens the control panel.
setlocal
cd /d "%~dp0"
set PANEL=http://127.0.0.1:8787/yonetim

rem Already running: just open the panel
curl -s -o nul "%PANEL%/durum" && goto open

rem First run: Python packages
python -c "import pynput, qrcode" 2>nul || python -m pip install --quiet pynput "qrcode[pil]"

rem First run: download the phone app (the pairing page also links to it on GitHub)
if not exist wristnext.apk curl -sfL -o wristnext.apk https://github.com/mustafa-akgul/wristnext/releases/latest/download/wristnext.apk
if exist wristnext.apk for %%A in (wristnext.apk) do if %%~zA LSS 1000 del wristnext.apk

start "WristNext server" /min python -X utf8 windows\central_windows.py

for /l %%i in (1,1,15) do (
  curl -s -o nul "%PANEL%/durum" && goto open
  timeout /t 1 /nobreak >nul
)
echo Server did not start. Check the "WristNext server" window.
pause
exit /b 1

:open
start "" msedge --app=%PANEL% --window-size=372,700
exit /b 0
