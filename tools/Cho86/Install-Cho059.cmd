@echo off
setlocal
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Install-Cho059.ps1" -Launch
if errorlevel 1 (
  echo Installation failed. See the message above.
  pause
  exit /b 1
)
pause
