@echo off
title Compilador y Cargador Firmware Arduino Nano
echo ========================================================
echo   SISTEMA DE SECADO IOT - FIRMWARE ARDUINO NANO
echo ========================================================

cd /d "%~dp0"

set "CLI_EXE="
where arduino-cli >nul 2>nul
if %ERRORLEVEL% equ 0 (
    set "CLI_EXE=arduino-cli"
) else if exist "%LOCALAPPDATA%\Programs\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe" (
    set "CLI_EXE=%LOCALAPPDATA%\Programs\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe"
)

if "%CLI_EXE%"=="" (
    echo [AVISO] 'arduino-cli' no fue detectado en PATH ni en Arduino IDE.
    echo Puedes compilar abriendo el archivo en Arduino IDE:
    echo   firmware\arduino_secado\arduino_secado.ino
    echo   - Placa: Arduino Nano
    echo   - Procesador: ATmega328P (Old Bootloader o regular)
    echo   - Puerto: COM4
    echo   - Librerias: DHT sensor library, OneWire, DallasTemperature, LiquidCrystal I2C
    echo.
    pause
    exit /b 1
)

echo [OK] Compilador detectado: %CLI_EXE%
echo.
echo Selecciona una opcion:
echo   [1] Compilar firmware (verificar sintaxis)
echo   [2] Compilar y SUBIR al Arduino Nano (COM4)
echo.
set /p OPCION="Ingresa tu opcion (1 o 2, por defecto 2): "
if "%OPCION%"=="" set OPCION=2

if "%OPCION%"=="1" goto :COMPILAR_SOLO
if "%OPCION%"=="2" goto :COMPILAR_Y_SUBIR

:COMPILAR_SOLO
echo.
echo Compilando sketch para Arduino Nano (ATmega328P Old Bootloader)...
"%CLI_EXE%" compile --fqbn arduino:avr:nano:cpu=atmega328old firmware\arduino_secado
if %ERRORLEVEL% equ 0 (
    echo.
    echo ========================================================
    echo   [EXITO] Compilacion completada correctamente!
    echo ========================================================
) else (
    echo [INTENTO 2] Probando con ATmega328P estandar...
    "%CLI_EXE%" compile --fqbn arduino:avr:nano:cpu=atmega328 firmware\arduino_secado
)
pause
exit /b 0

:COMPILAR_Y_SUBIR
echo.
echo ========================================================
echo   ATENCION: Para subir el firmware, el puerto COM4 no debe
echo   estar ocupado por el puente serial de Streamlit ni otra app.
echo   Si tienes el puente activo, detenlo primero o desconecta
echo   y vuelve a conectar el cable USB si esta bloqueado.
echo ========================================================
echo.
set /p PUERTO="Puerto COM del Arduino (por defecto COM4): "
if "%PUERTO%"=="" set PUERTO=COM4

echo.
echo 1/2 Compilando sketch...
"%CLI_EXE%" compile --fqbn arduino:avr:nano:cpu=atmega328old firmware\arduino_secado
if %ERRORLEVEL% neq 0 (
    echo [ERROR] La compilacion fallo.
    pause
    exit /b 1
)

echo.
echo 2/2 Subiendo al Arduino en %PUERTO% (Old Bootloader)...
"%CLI_EXE%" upload -p %PUERTO% --fqbn arduino:avr:nano:cpu=atmega328old firmware\arduino_secado
if %ERRORLEVEL% equ 0 (
    echo.
    echo ========================================================
    echo   [EXITO] Firmware subido correctamente al Arduino Nano!
    echo   Ya puedes reiniciar el puente serial en Streamlit.
    echo ========================================================
) else (
    echo.
    echo [REINTENTO] Probando con ATmega328P estandar (Bootloader nuevo)...
    "%CLI_EXE%" compile --fqbn arduino:avr:nano:cpu=atmega328 firmware\arduino_secado
    "%CLI_EXE%" upload -p %PUERTO% --fqbn arduino:avr:nano:cpu=atmega328 firmware\arduino_secado
    if %ERRORLEVEL% equ 0 (
        echo.
        echo ========================================================
        echo   [EXITO] Firmware subido correctamente con bootloader estandar!
        echo ========================================================
    ) else (
        echo.
        echo [ERROR] No se pudo subir. Verifica que el puente serial este cerrado
        echo y que ninguna otra aplicacion tenga abierto el puerto %PUERTO%.
    )
)
pause
exit /b 0
