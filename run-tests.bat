@echo off
REM Script para executar testes
REM Controle Financeiro - Tests Runner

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
echo ║        EXECUTANDO TESTES UNITÁRIOS...                      ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.

"%PYTHON_EXE%" tests.py

echo.
pause
