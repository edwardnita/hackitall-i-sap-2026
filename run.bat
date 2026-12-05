@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PATH=%USERPROFILE%\.localin;%PATH%"
where uv >nul 2>nul
if errorlevel 1 goto find_python
uv python find --no-python-downloads ">=3.11" >nul 2>nul
if not errorlevel 1 goto uv_installed

:find_python
py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
if not errorlevel 1 goto use_py
python -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
if not errorlevel 1 goto use_python
where uv >nul 2>nul
if not errorlevel 1 goto uv_download
echo Python 3.11 or newer is required to launch the bot.
exit /b 2

:uv_installed
uv run --no-cache --no-project --no-python-downloads --python ">=3.11" python -m bot.supervisor %*
exit /b %errorlevel%

:use_py
py -3 -m bot.supervisor %*
exit /b %errorlevel%

:use_python
python -m bot.supervisor %*
exit /b %errorlevel%

:uv_download
uv run --no-cache --no-project --python ">=3.11" python -m bot.supervisor %*
exit /b %errorlevel%
