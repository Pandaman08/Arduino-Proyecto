@echo off
title Secado IoT - App Móvil (Microsoft Edge)
echo ========================================================
echo   Iniciando Secado IoT - App Movil en Microsoft Edge
echo ========================================================
echo.

cd /d "%~dp0mobile\secado_iot_app"
if not exist "pubspec.yaml" (
    cd /d "%~dp0secado_iot_app"
)

if not exist "pubspec.yaml" (
    echo [ERROR] No se encontro el archivo pubspec.yaml del proyecto Flutter.
    pause
    exit /b 1
)

echo [OK] Carpeta del proyecto Flutter localizada: %CD%
echo Ejecutando: flutter run -d edge
echo.

flutter run -d edge
if %ERRORLEVEL% neq 0 (
    if exist "C:\Users\jeanm\Downloads\src\flutter\bin\flutter.bat" (
        echo Reintentando con ruta absoluta del SDK Flutter...
        "C:\Users\jeanm\Downloads\src\flutter\bin\flutter.bat" run -d edge
    )
)

pause
