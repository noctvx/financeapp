@echo off
REM Script para ver exemplos de uso
REM Controle Financeiro - Examples

setlocal enabledelayedexpansion

set PYTHON_PATH=C:\python-portable
set PYTHON_EXE=%PYTHON_PATH%\python.exe

if not exist "%PYTHON_EXE%" (
    echo.
    echo ╔═════════════════════════════════════════════════════════════╗
    echo ║ ERRO: Python não encontrado em %PYTHON_PATH%
    echo ╚═════════════════════════════════════════════════════════════╝
    echo.
    pause
    exit /b 1
)

set PATH=%PYTHON_PATH%;%PATH%
cd /d "%~dp0"

echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║        EXEMPLOS DE USO - MENU INTERATIVO                   ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.

"%PYTHON_EXE%" examples.py

echo.
pause
