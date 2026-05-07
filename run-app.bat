@echo off
REM Script para adicionar Python ao PATH e executar a aplicação
REM Controle Financeiro - Windows Launcher

setlocal enabledelayedexpansion

REM Definir caminho do Python portável
set PYTHON_PATH=C:\python-portable
set PYTHON_EXE=%PYTHON_PATH%\python.exe

REM Verificar se Python existe
if not exist "%PYTHON_EXE%" (
    echo.
    echo ╔═════════════════════════════════════════════════════════════╗
    echo ║ ERRO: Python não encontrado em %PYTHON_PATH%
    echo ║ Instale Python em C:\python-portable ou modifique este script
    echo ╚═════════════════════════════════════════════════════════════╝
    echo.
    pause
    exit /b 1
)

REM Adicionar Python ao PATH temporariamente
set PATH=%PYTHON_PATH%;%PATH%

REM Ir para o diretório do projeto
cd /d "%~dp0"

echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║     CONTROLE FINANCEIRO PESSOAL - INICIANDO...            ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.
echo Versão Python: 
"%PYTHON_EXE%" --version
echo.

REM Executar a aplicação
"%PYTHON_EXE%" main.py

pause
