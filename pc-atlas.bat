@echo off
rem Lend this Windows computer to the team's strategy atlas for tonight (see docs\JOIN.md).
rem It waits for the go-ahead by itself, then plays simulated matches until the hours are used up (default 10).
rem Close the window to stop; start it again to carry on. Extra options pass through, e.g.
rem   join.bat --gentle            half the cores at the lowest priority, for a computer you keep using
rem   join.bat --hours 6 --workers 12
rem pc-atlas.bat and join.bat are the same file under two names.
cd /d "%~dp0"
where git >nul 2>nul || (echo Git is missing: install it from https://git-scm.com/download/win and start this again. & pause & exit /b 1)
git pull --ff-only || echo Could not update the code ^(offline?^). Carrying on with this copy.
rem uv fetches Python 3.12 if the PC has none. This is uv's own documented installer; the policy switch applies to that one command only.
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
where uv >nul 2>nul || powershell -NoProfile -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv run --quiet --no-project --python 3.12 python tools\pc_atlas.py %*
pause
