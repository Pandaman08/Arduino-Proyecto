@echo off
title Secado IoT - Generar APK Android
echo ========================================================
echo   Compilando Secado IoT - Instalador APK para Android
echo ========================================================
echo.

cd /d "%~dp0"
if not defined ANDROID_HOME (
    if exist "%LOCALAPPDATA%\Android\Sdk" (
        set "ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk"
        echo [OK] Android SDK detectado en: %LOCALAPPDATA%\Android\Sdk
    )
)

echo [INFO] Ejecutando: flutter build apk --release
echo.

flutter build apk --release
if %ERRORLEVEL% neq 0 (
    if exist "C:\Users\jeanm\Downloads\src\flutter\bin\flutter.bat" (
        echo Reintentando con ruta absoluta del SDK Flutter...
        "C:\Users\jeanm\Downloads\src\flutter\bin\flutter.bat" build apk --release
    )
)

if exist "build\app\outputs\flutter-apk\app-release.apk" (
    echo.
    echo ========================================================
    echo  [EXITO] APK generado exitosamente en:
    echo  %CD%\build\app\outputs\flutter-apk\app-release.apk
    echo ========================================================
)

pause
