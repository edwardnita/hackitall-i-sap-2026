@echo off
setlocal
cd /d "%~dp0"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
where uv >nul 2>nul || (
  echo Install uv before launching the bot.
  exit /b 2
)
uv run --no-cache --no-project --python ">=3.11" python -m bot.supervisor %*
exit /b %errorlevel%
