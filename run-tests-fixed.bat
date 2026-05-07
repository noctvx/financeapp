@echo off
REM Wrapper para rodar testes com PYTHONPATH correto

setlocal enabledelayedexpansion

set PYTHON_PATH=C:\python-portable
set PYTHON_EXE=%PYTHON_PATH%\python.exe
set PROJECT_DIR=%~dp0
set PYTHONPATH=%PROJECT_DIR%

if not exist "%PYTHON_EXE%" (
    echo Python não encontrado!
    pause
    exit /b 1
)

cd /d "%PROJECT_DIR%"

echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║        TESTES UNITÁRIOS - CONTROLE FINANCEIRO             ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.

"%PYTHON_EXE%" -c "import sys; sys.path.insert(0, '.'); exec(open('tests.py').read())"

pause
