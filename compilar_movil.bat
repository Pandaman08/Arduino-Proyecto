@echo off
title Compilador App Android Flutter - Secado IoT
echo ========================================================
echo   COMPILACION DE LA APP MOVIL FLUTTER (ANDROID)
echo ========================================================

cd /d "%~dp0mobile\secado_iot_app"

where flutter >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo [AVISO] 'flutter' no fue detectado en tu PATH.
    echo Asegurate de tener Flutter SDK instalado (version 3.47.9 o compatible con Dart 3.5+)
    echo y agregado a las variables de entorno PATH.
    echo.
    pause
    exit /b 1
)

echo 1. Descargando dependencias de Flutter...
call flutter pub get

echo 2. Analizando codigo Dart...
call flutter analyze

echo 3. Ejecutando pruebas de la app movil...
call flutter test

echo 4. Compilando APK (Debug)...
call flutter build apk --debug

echo.
echo ========================================================
echo   Si la compilacion termino sin errores, tu APK esta en:
echo   mobile\secado_iot_app\build\app\outputs\flutter-apk\app-debug.apk
echo ========================================================
pause
