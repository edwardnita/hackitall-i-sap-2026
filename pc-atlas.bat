@echo off
rem Windows PC as a second machine for the strategy atlas. Start it any time: it waits for the atlas by itself,
rem then computes until the hours are used up (default 10). Close the window to stop; start again to carry on.
rem Extra args pass through, e.g.  pc-atlas.bat --hours 6 --workers 12
cd /d "%~dp0"
git pull --ff-only
rem uv fetches Python 3.12 if the PC has none. This is uv's own documented installer; the policy switch applies to that one command only.
where uv >nul 2>nul || powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
uv run --quiet --no-project --python 3.12 python tools\pc_atlas.py %*
pause
