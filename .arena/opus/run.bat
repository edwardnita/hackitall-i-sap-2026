@echo off
rem Update to the latest version and start the bot. Extra args pass through (e.g. --sim 1000).
cd /d "%~dp0"
git pull --ff-only
where uv >nul 2>nul || powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
uv run --quiet --with-requirements requirements.txt python -m bot.main %*
pause
