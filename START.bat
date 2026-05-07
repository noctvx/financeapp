@echo off
REM Menu Principal - Controle Financeiro
REM Script principal para Windows

setlocal enabledelayedexpansion

set PYTHON_PATH=C:\python-portable
set PYTHON_EXE=%PYTHON_PATH%\python.exe

if not exist "%PYTHON_EXE%" (
    echo.
    echo ╔═════════════════════════════════════════════════════════════╗
    echo ║ ERRO: Python não encontrado em %PYTHON_PATH%
    echo ║                                                             ║
    echo ║ Por favor, execute o comando no PowerShell:              ║
    echo ║                                                             ║
    echo ║ C:\python-portable\python.exe main.py                    ║
    echo ╚═════════════════════════════════════════════════════════════╝
    echo.
    pause
    exit /b 1
)

set PATH=%PYTHON_PATH%;%PATH%
cd /d "%~dp0"

:menu
cls
echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║                                                             ║
echo ║          CONTROLE FINANCEIRO PESSOAL - MENU PRINCIPAL      ║
echo ║                                                             ║
echo ║              Inspirado em Nubank                           ║
echo ║    Lógica Forte • Cálculos Precisos • Visual Claro        ║
echo ║                                                             ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.
echo  1. ► Iniciar Aplicação Principal
echo.
echo  2. ► Executar Testes Unitários
echo.
echo  3. ► Ver Exemplos de Uso
echo.
echo  4. ► Ver Guia Rápido
echo.
echo  5. ► Setup/Configuração
echo.
echo  0. ► Sair
echo.
echo ─────────────────────────────────────────────────────────────
echo.
set /p choice="Escolha uma opção (0-5): "

if "%choice%"=="1" goto run_app
if "%choice%"=="2" goto run_tests
if "%choice%"=="3" goto run_examples
if "%choice%"=="4" goto run_quick_ref
if "%choice%"=="5" goto run_setup
if "%choice%"=="0" goto end
goto invalid

:run_app
cls
echo.
echo ⏳ Iniciando aplicação...
echo.
"%PYTHON_EXE%" main.py
goto menu

:run_tests
cls
echo.
echo ⏳ Executando testes...
echo.
"%PYTHON_EXE%" tests.py
goto menu

:run_examples
cls
echo.
echo ⏳ Carregando exemplos...
echo.
"%PYTHON_EXE%" examples.py
goto menu

:run_quick_ref
cls
echo.
echo ⏳ Carregando guia rápido...
echo.
"%PYTHON_EXE%" QUICK_REFERENCE.py
goto menu

:run_setup
cls
echo.
echo ⏳ Carregando setup...
echo.
"%PYTHON_EXE%" SETUP.py
goto menu

:invalid
cls
echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║ OPÇÃO INVÁLIDA!
echo ╚═════════════════════════════════════════════════════════════╝
echo.
timeout /t 2 >nul
goto menu

:end
cls
echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║ Até logo! 👋
echo ╚═════════════════════════════════════════════════════════════╝
echo.
exit /b 0
