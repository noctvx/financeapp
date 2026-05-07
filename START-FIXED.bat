@echo off
REM Menu Principal Melhorado - Controle Financeiro

setlocal enabledelayedexpansion

set PYTHON_PATH=C:\python-portable
set PYTHON_EXE=%PYTHON_PATH%\python.exe
set PROJECT_DIR=%~dp0

if not exist "%PYTHON_EXE%" (
    echo.
    echo ╔═════════════════════════════════════════════════════════════╗
    echo ║ ERRO: Python não encontrado
    echo ║ Execute no PowerShell para instalar automaticamente
    echo ╚═════════════════════════════════════════════════════════════╝
    echo.
    pause
    exit /b 1
)

:menu
cls
echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║                                                             ║
echo ║          CONTROLE FINANCEIRO PESSOAL - MENU                ║
echo ║                                                             ║
echo ║           Inspirado em Nubank                              ║
echo ║   Lógica Forte • Cálculos Precisos • Visual Claro         ║
echo ║                                                             ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.
echo  1. ► Iniciar Aplicação Principal
echo.
echo  2. ► Executar Testes (20+ testes unitários)
echo.
echo  3. ► Ver Exemplos de Uso (5 exemplos práticos)
echo.
echo  4. ► Ver Guia Rápido
echo.
echo  5. ► Informações do Sistema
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
if "%choice%"=="5" goto run_info
if "%choice%"=="0" goto end
goto invalid

:run_app
cls
echo.
echo ⏳ Iniciando aplicação...
echo.
cd /d "%PROJECT_DIR%"
"%PYTHON_EXE%" -c "import sys; sys.path.insert(0, '.'); exec(open('main.py').read())"
goto menu

:run_tests
cls
echo.
echo ⏳ Executando testes unitários...
echo.
cd /d "%PROJECT_DIR%"
"%PYTHON_EXE%" -c "import sys; sys.path.insert(0, '.'); import unittest; from tests import *; unittest.main(argv=[''], verbosity=2, exit=False)"
echo.
pause
goto menu

:run_examples
cls
echo.
echo ⏳ Carregando exemplos...
echo.
cd /d "%PROJECT_DIR%"
"%PYTHON_EXE%" -c "import sys; sys.path.insert(0, '.'); exec(open('examples.py').read())"
goto menu

:run_quick_ref
cls
echo.
echo ⏳ Carregando guia rápido...
echo.
cd /d "%PROJECT_DIR%"
"%PYTHON_EXE%" QUICK_REFERENCE.py
echo.
pause
goto menu

:run_info
cls
echo.
echo ╔═════════════════════════════════════════════════════════════╗
echo ║              INFORMAÇÕES DO SISTEMA                         ║
echo ╚═════════════════════════════════════════════════════════════╝
echo.
echo Projeto: Controle Financeiro Pessoal
echo Localização: %PROJECT_DIR%
echo.
echo Python:
"%PYTHON_EXE%" --version
echo Caminho: "%PYTHON_EXE%"
echo.
echo Arquivos do Projeto:
echo   ✓ models.py         - Modelos de dados
echo   ✓ services.py       - Lógica de negócio
echo   ✓ formatter.py      - Formatação visual
echo   ✓ main.py           - Aplicação principal
echo   ✓ tests.py          - 19 testes unitários
echo   ✓ examples.py       - 5 exemplos avançados
echo.
echo Documentação:
echo   ✓ README.md         - Documentação completa
echo   ✓ DEVELOPMENT.md    - Guia técnico
echo   ✓ PROJECT_SUMMARY.md - Resumo do projeto
echo   ✓ QUICK_REFERENCE.py - Guia rápido
echo.
echo ╚═════════════════════════════════════════════════════════════╝
echo.
pause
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
echo ║                                                             ║
echo ║ Para mais informações, abra: README.md
echo ╚═════════════════════════════════════════════════════════════╝
echo.
exit /b 0
