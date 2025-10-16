@echo off
echo Starting Steroids-Util...

REM Check if pyvenv.cfg exists, create it if missing
if not exist ".venv\pyvenv.cfg" (
    echo Creating missing pyvenv.cfg file...
    echo home = C:\Python312 > .venv\pyvenv.cfg
    echo implementation = CPython >> .venv\pyvenv.cfg
    echo version_info = 3.12.3.final.0 >> .venv\pyvenv.cfg
    echo include-system-site-packages = false >> .venv\pyvenv.cfg
    echo base-prefix = C:\Python312 >> .venv\pyvenv.cfg
    echo base-exec-prefix = C:\Python312 >> .venv\pyvenv.cfg
    echo base-executable = C:\Python312\python.exe >> .venv\pyvenv.cfg
)

uv run app/main.py
pause
