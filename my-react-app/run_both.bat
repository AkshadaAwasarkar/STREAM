@echo off
echo Starting Backend and Frontend...
echo.

REM Start backend in a new window
start "Backend Server" cmd /k "cd /d %~dp0 && python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in a new window
start "Frontend Server" cmd /k "cd /d %~dp0 && npm run dev"

echo.
echo Both servers are starting in separate windows...
echo Backend: http://127.0.0.1:8000
echo Frontend: http://localhost:5173
echo.
pause
