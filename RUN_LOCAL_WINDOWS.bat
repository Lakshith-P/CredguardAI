@echo off
set ROOT=%~dp0
if not exist "%ROOT%.venv\Scripts\python.exe" (
  echo Python environment not found. Run the setup commands in README.md first.
  pause
  exit /b 1
)
if not exist "%ROOT%frontend\node_modules" (
  echo Frontend dependencies not found. Run npm install inside frontend first.
  pause
  exit /b 1
)
start "CredGuard API" cmd /k "cd /d "%ROOT%backend" && call "%ROOT%.venv\Scripts\activate.bat" && uvicorn app:app --reload --host 127.0.0.1 --port 8000"
start "CredGuard Web" cmd /k "cd /d "%ROOT%frontend" && npm run dev"
echo Started backend and frontend in separate windows.
echo Frontend: http://localhost:5173
echo API docs: http://127.0.0.1:8000/docs
pause
