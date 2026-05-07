#!/usr/bin/env python3
"""
SETUP.py - Instruções de Configuração
Script informativo sobre o projeto
"""

import os
import sys


def print_header():
    """Exibe cabeçalho do setup."""
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        CONTROLE FINANCEIRO PESSOAL - SETUP E CONFIGURAÇÃO        ║
║                                                                   ║
║                  Inspirado no código do Nubank                    ║
║          Lógica Forte • Cálculos Precisos • Visual Claro         ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)


def print_requirements():
    """Exibe requisitos do projeto."""
    print("""
📋 REQUISITOS
─────────────────────────────────────────────────────────────────

Obrigatório:
  • Python 3.8 ou superior
  
Opcional:
  • Nenhum! Usando apenas biblioteca padrão

Verificar versão Python:
  $ python --version

Se precisar instalar Python:
  1. Visite python.org
  2. Baixe a versão 3.8+
  3. Execute o instalador
  4. Marque "Add Python to PATH"
    """)


def print_installation():
    """Exibe instruções de instalação."""
    print("""
🚀 INSTALAÇÃO
─────────────────────────────────────────────────────────────────

1. Navegue até o diretório do projeto:
   $ cd c:\\Users\\usuario\\Documents\\VS Code\\finance-app

2. Verifique se o Python está instalado:
   $ python --version

3. Pronto! Não há dependências para instalar

Estrutura do projeto:
  finance-app/
  ├── main.py              ← Executar aqui
  ├── models.py            ← Modelos de dados
  ├── services.py          ← Lógica de negócio
  ├── formatter.py         ← Formatação visual
  ├── tests.py             ← Testes unitários
  ├── examples.py          ← Exemplos de uso
  ├── README.md            ← Documentação principal
  ├── DEVELOPMENT.md       ← Guia técnico
  ├── PROJECT_SUMMARY.md   ← Resumo do projeto
  ├── QUICK_REFERENCE.py   ← Guia rápido
  └── requirements.txt     ← Dependências (vazias)
    """)


def print_quick_start():
    """Exibe quick start."""
    print("""
⚡ QUICK START
─────────────────────────────────────────────────────────────────

Executar a aplicação:
  $ python main.py
  
  Recursos:
    • Dashboard com indicadores
    • Registrar entradas e saídas
    • Análises por categoria
    • Comparativo mensal

Executar testes:
  $ python tests.py
  
  Contém:
    • 20+ testes unitários
    • Validações de domínio
    • Cálculos financeiros
    • Casos extremos

Ver exemplos:
  $ python examples.py
  
  5 exemplos práticos:
    1. Relatório completo
    2. Comparativo anual
    3. Análise de gastos
    4. Top transações
    5. Projeções

Ver guia rápido:
  $ python QUICK_REFERENCE.py
    """)


def print_features():
    """Exibe principais funcionalidades."""
    print("""
✨ FUNCIONALIDADES
─────────────────────────────────────────────────────────────────

Entradas (Receitas):
  ✓ Salário
  ✓ Freelance
  ✓ Reembolsos
  ✓ Outras rendas

Saídas (Despesas):
  ✓ Aluguel
  ✓ Alimentação
  ✓ Transporte
  ✓ Lazer
  ✓ Saúde
  ✓ Educação
  ✓ Assinaturas
  ✓ Outras

Saldo Mensal:
  ✓ Cálculo automático
  ✓ Indicadores de saúde
  ✓ Taxa de economia
  ✓ Saldo acumulado

Análises:
  ✓ Por categoria
  ✓ Maiores transações
  ✓ Comparativo anual
  ✓ Gráficos visuais
    """)


def print_structure():
    """Exibe estrutura da arquitetura."""
    print("""
🏗️  ARQUITETURA
─────────────────────────────────────────────────────────────────

Camadas:

1. Interface (main.py)
   └─ Menu interativo
   └─ Captura de entrada do usuário
   └─ Tratamento de erros

2. Serviços (services.py)
   └─ Lógica de negócio
   └─ Cálculos financeiros
   └─ Orquestração de operações

3. Modelos (models.py)
   └─ Entidades de domínio
   └─ Validações rigorosas
   └─ Type hints completos

4. Apresentação (formatter.py)
   └─ Formatação visual
   └─ Cores ANSI
   └─ Tabelas e gráficos

Princípios:
  • Separação de responsabilidades
  • Domain-Driven Design
  • SOLID principles
  • Clean Code
    """)


def print_usage_example():
    """Exibe exemplo de uso."""
    print("""
📝 EXEMPLO DE USO
─────────────────────────────────────────────────────────────────

from services import FinanceService
from decimal import Decimal

# Criar serviço
service = FinanceService()

# Adicionar uma receita
service.adicionar_entrada(
    "Salário",
    Decimal("5000.00"),
    2026, 4,
    "Renda"
)

# Adicionar uma despesa
service.adicionar_saida(
    "Aluguel",
    Decimal("1500.00"),
    2026, 4,
    "Aluguel"
)

# Obter resumo
resumo = service.obter_resumo(2026, 4)

print(f"Saldo: R$ {resumo.saldo:.2f}")
print(f"Taxa Economia: {100 - float(resumo.percentual_saida()):.1f}%")

# Maiores saídas
maiores = service.obter_maiores_saidas(2026, 4, 5)
for t in maiores:
    print(f"{t.descricao}: R$ {t.valor:.2f}")
    """)


def print_menu_structure():
    """Exibe estrutura do menu."""
    print("""
📊 ESTRUTURA DO MENU
─────────────────────────────────────────────────────────────────

Menu Principal (8 opções):

1. Ver resumo mensal
   └─ Dashboard com todos os indicadores

2. Adicionar entrada
   └─ Registrar uma receita
   └─ Escolher categoria

3. Adicionar saída
   └─ Registrar uma despesa
   └─ Escolher categoria pré-definida

4. Ver transações
   └─ Lista completa do mês
   └─ Ordenadas por data

5. Análise por categoria
   └─ Tabelas de totais
   └─ Gráficos de barras

6. Mudar período
   └─ Selecionar outro mês
   └─ Selecionar outro ano

7. Maiores transações
   └─ Top 5 entradas
   └─ Top 5 saídas

8. Comparativo acumulado
   └─ Saldo acumulado do ano
   └─ Gráfico visual
    """)


def print_quality_metrics():
    """Exibe métricas de qualidade."""
    print("""
✅ QUALIDADE DO CÓDIGO
─────────────────────────────────────────────────────────────────

Type Safety:
  ✓ 100% type hints em modelos
  ✓ 100% type hints em serviços
  ✓ 90% em outras camadas

Validações:
  ✓ Rigorosas em modelos
  ✓ Tratamento de erros explícito
  ✓ Mensagens de erro úteis

Testes:
  ✓ 20+ testes unitários
  ✓ Casos extremos cobertos
  ✓ Validações de cálculos

Documentação:
  ✓ Docstrings completas
  ✓ README.md
  ✓ DEVELOPMENT.md
  ✓ Exemplos práticos

Código:
  ✓ Clean Code
  ✓ SOLID principles
  ✓ DDD
  ✓ Sem dependências externas
    """)


def print_troubleshooting():
    """Exibe resolução de problemas."""
    print("""
🔧 RESOLUÇÃO DE PROBLEMAS
─────────────────────────────────────────────────────────────────

Python não encontrado:
  Problema: "python: command not found"
  Solução: 
    1. Instale Python 3.8+
    2. Adicione ao PATH durante instalação
    3. Reinicie o terminal

Erro: ModuleNotFoundError
  Problema: Módulos padrão não encontrados
  Solução:
    1. Verifique versão Python (python --version)
    2. Pode ser arquivo corrompido - baixe novamente

Caracteres especiais não aparecem
  Problema: Terminal não suporta UTF-8
  Solução:
    1. Use terminal moderno (Windows Terminal)
    2. Ou desative cores (edite formatter.py)

Números com vírgula não funcionam
  Problema: Separador decimal regional
  Solução:
    Use ponto: 1500.00 ao invés de 1500,00
    A conversão para vírgula é apenas visual

Erro ao salvar (sem persistência)
  Esperado: Dados são perdidos ao fechar
  Solução: Estenda com persistência em JSON/DB
    """)


def print_next_steps():
    """Exibe próximos passos."""
    print("""
🎯 PRÓXIMOS PASSOS
─────────────────────────────────────────────────────────────────

Imediato (hoje):
  1. Execute: python main.py
  2. Explore o menu
  3. Adicione suas transações
  4. Veja o resumo

Curto Prazo (semana):
  1. Execute: python examples.py
  2. Leia: README.md e DEVELOPMENT.md
  3. Execute: python tests.py
  4. Customize categorias

Médio Prazo (mês):
  1. Analise seus gastos
  2. Identifique padrões
  3. Estude o código
  4. Tente estender

Longo Prazo:
  1. Implemente persistência
  2. Crie interface web
  3. Integre com APIs
  4. Adicione previsões
    """)


def print_resources():
    """Exibe recursos."""
    print("""
📚 RECURSOS
─────────────────────────────────────────────────────────────────

Documentação Interna:
  • README.md - Visão geral completa
  • DEVELOPMENT.md - Guia técnico
  • PROJECT_SUMMARY.md - Resumo do projeto
  • QUICK_REFERENCE.py - Guia rápido

Código:
  • models.py - Entidades bem documentadas
  • services.py - Lógica bem estruturada
  • formatter.py - Visual agradável
  • tests.py - Exemplos de testes

Exemplos:
  • examples.py - 5 exemplos práticos

Referência Rápida:
  $ python QUICK_REFERENCE.py
    """)


def main():
    """Função principal."""
    print_header()
    print_requirements()
    input("Pressione ENTER para continuar...")
    
    print_installation()
    input("Pressione ENTER para continuar...")
    
    print_quick_start()
    input("Pressione ENTER para continuar...")
    
    print_features()
    input("Pressione ENTER para continuar...")
    
    print_structure()
    input("Pressione ENTER para continuar...")
    
    print_usage_example()
    input("Pressione ENTER para continuar...")
    
    print_menu_structure()
    input("Pressione ENTER para continuar...")
    
    print_quality_metrics()
    input("Pressione ENTER para continuar...")
    
    print_troubleshooting()
    input("Pressione ENTER para continuar...")
    
    print_next_steps()
    input("Pressione ENTER para continuar...")
    
    print_resources()
    
    print("""
═════════════════════════════════════════════════════════════════════

Pronto para começar?

  $ python main.py

Boa sorte! 🚀

═════════════════════════════════════════════════════════════════════
    """)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrompido.")
        sys.exit(1)
