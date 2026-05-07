@echo off
REM Controle Financeiro - Script de Execução (Windows)
REM Este script facilita a execução da aplicação e dos testes

setlocal enabledelayedexpansion

:menu
cls
echo ╔════════════════════════════════════════════════════════════╗
echo ║          CONTROLE FINANCEIRO PESSOAL - MENU              ║
echo ╠════════════════════════════════════════════════════════════╣
echo ║                                                            ║
echo ║  1. Iniciar Aplicação                                     ║
echo ║  2. Executar Testes                                       ║
echo ║  3. Ver Exemplos de Uso                                   ║
echo ║  4. Ver Documentação                                      ║
echo ║  0. Sair                                                  ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

set /p choice="Escolha uma opção: "

if "%choice%"=="1" goto run_app
if "%choice%"=="2" goto run_tests
if "%choice%"=="3" goto run_examples
if "%choice%"=="4" goto show_docs
if "%choice%"=="0" goto end

echo.
echo Opção inválida!
timeout /t 2 >nul
goto menu

:run_app
cls
echo ═════════════════════════════════════════════════════════════
echo Iniciando Controle Financeiro...
echo ═════════════════════════════════════════════════════════════
echo.
python main.py
echo.
pause
goto menu

:run_tests
cls
echo ═════════════════════════════════════════════════════════════
echo Executando Testes Unitários...
echo ═════════════════════════════════════════════════════════════
echo.
python tests.py
echo.
pause
goto menu

:run_examples
cls
echo ═════════════════════════════════════════════════════════════
echo Exemplos de Uso
echo ═════════════════════════════════════════════════════════════
echo.
python examples.py
echo.
pause
goto menu

:show_docs
cls
echo ═════════════════════════════════════════════════════════════
echo Documentação
echo ═════════════════════════════════════════════════════════════
echo.
echo Arquivos disponíveis:
echo   - README.md         : Documentação Principal
echo   - DEVELOPMENT.md    : Guia de Desenvolvimento
echo   - examples.py       : Exemplos Práticos
echo.
echo Abrindo README.md...
echo.
start notepad README.md
echo.
pause
goto menu

:end
cls
echo ═════════════════════════════════════════════════════════════
echo Até logo!
echo ═════════════════════════════════════════════════════════════
