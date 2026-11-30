@echo off
title Configuracion de Entorno Python - Monitor IoT Secado
echo ========================================================
echo   CONFIGURANDO ENTORNO VIRTUAL Y DEPENDENCIAS (PYTHON)
echo ========================================================

cd /d "%~dp0"

echo 1. Creando entorno virtual .venv...
python -m venv .venv
if %ERRORLEVEL% neq 0 (
    echo [ERROR] No se pudo crear el entorno virtual. Asegurate de tener Python instalado y en tu PATH.
    pause
    exit /b %ERRORLEVEL%
)

echo 2. Actualizando pip e instalando dependencias de requirements.txt...
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Hubo un error al instalar las dependencias.
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo ========================================================
echo   INSTALACION COMPLETADA CON EXITO!
echo   Ya puedes ejecutar "iniciar_web.bat" o los comandos en tu CMD.
echo ========================================================
pause
