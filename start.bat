@echo off
echo =================================================
echo         INICIANDO APLICACION UPSCHOLAR
echo =================================================

if not exist "backend/.venv/Scripts/activate.bat" (
    echo ERROR: El entorno virtual no existe. Por favor, ejecuta install.bat primero.
    pause
    exit /b 1
)

echo Iniciando Backend en http://localhost:8000...
start "UPScholar Backend" cmd /k "cd backend && .\.venv\Scripts\activate.bat && uvicorn app.main:app --host 127.0.0.1 --port 8000"

echo.
echo Iniciando Frontend en http://localhost:8080...
echo (El servidor del frontend se ejecutara en esta ventana)
cd frontend/app && py -3.11 -m http.server 8080
