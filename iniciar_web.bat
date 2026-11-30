@echo off
title Servidor Web IoT - Streamlit (Monitor Secado Cafe y Cacao)
echo ========================================================
echo   INICIANDO APLICACION WEB / GATEWAY IOT (STREAMLIT)
echo ========================================================

cd /d "%~dp0"

if not exist ".venv\Scripts\activate.bat" (
    echo [AVISO] El entorno virtual .venv no existe. Ejecutando setup_entorno.bat primero...
    call setup_entorno.bat
)

call .venv\Scripts\activate.bat
echo Abriendo la aplicacion en http://localhost:8501 ...
python -m streamlit run app.py
pause
