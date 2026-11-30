@echo off
title Suite de Pruebas Unitarias - Pytest
echo ========================================================
echo   EJECUTANDO PRUEBAS UNITARIAS AUTOMATIZADAS
echo ========================================================

cd /d "%~dp0"

if not exist ".venv\Scripts\activate.bat" (
    echo [ERROR] Primero debes crear el entorno ejecutando setup_entorno.bat
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat
python -m pytest tests\ -v
pause
