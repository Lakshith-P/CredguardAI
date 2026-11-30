@echo off
echo CredGuard AI setup helper
echo Run this from the extracted project folder.
py -3.12 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
echo Setup complete. Read README.md for notebook, API and frontend startup.
pause
