@echo off
REM Script melhorado para iniciar a aplicação
REM Controle Financeiro - App Launcher

setlocal enabledelayedexpansion

set PYTHON_PATH=C:\python-portable
set PYTHON_EXE=%PYTHON_PATH%\python.exe
set PROJECT_DIR=%~dp0

if not exist "%PYTHON_EXE%" (
    echo.
    echo ╔═════════════════════════════════════════════════════════════╗
    echo ║ ERRO: Python não encontrado em %PYTHON_PATH%
    echo ╚═════════════════════════════════════════════════════════════╝
    echo.
    pause
    exit /b 1
)

cd /d "%PROJECT_DIR%"

echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║     CONTROLE FINANCEIRO - INICIANDO...                    ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.

"%PYTHON_EXE%" -c "import sys; sys.path.insert(0, '.'); exec(open('main.py').read())"

pause
