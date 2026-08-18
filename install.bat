@echo off
echo =================================================
echo      INSTALADOR DE LA APLICACION UPSCHOLAR
echo =================================================

echo Verificando la instalacion de Python...
py -3.11 --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python 3.11 no esta instalado o no se encuentra.
    echo Por favor, instala Python 3.11 y asegurate de que el lanzador 'py.exe' este en el PATH.
    pause
    exit /b 1
)
echo Python 3.11 encontrado.

echo Creando entorno virtual para el backend en ./backend/.venv...
py -3.11 -m venv backend/.venv
if %errorlevel% neq 0 (
    echo ERROR: No se pudo crear el entorno virtual.
    pause
    exit /b 1
)

echo Activando entorno virtual e instalando dependencias...
call backend/.venv/Scripts/activate.bat

echo Actualizando pip y forzando la reinstalacion de todas las dependencias...
python -m pip install --upgrade pip >nul
pip install --no-cache-dir --upgrade --force-reinstall -r backend/requirements.txt

if %errorlevel% neq 0 (
    echo ERROR: Fallo la instalacion de dependencias de Python.
    pause
    exit /b 1
)

echo Descargando recursos de NLTK (stopwords)...
python -c "import nltk; nltk.download('stopwords')"

echo.
echo =================================================
echo      INSTALACION COMPLETADA CON EXITO
echo =================================================
echo.
echo Para iniciar la aplicacion, ejecuta el archivo: start.bat
echo.
pause
