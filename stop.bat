@echo off
echo =================================================
echo         DETENIENDO APLICACION UPSCHOLAR
echo =================================================
echo Cerrando el servidor del Backend...
taskkill /FI "WINDOWTITLE eq UPScholar Backend" /F /T >nul
echo Proceso de detencion finalizado.
pause
