"""
Quick Reference - Controle Financeiro
Guia rápido de referência
"""

print("""
╔══════════════════════════════════════════════════════════════════════╗
║                  CONTROLE FINANCEIRO PESSOAL                         ║
║                    QUICK REFERENCE GUIDE                             ║
╚══════════════════════════════════════════════════════════════════════╝

📁 ESTRUTURA
─────────────────────────────────────────────────────────────────────
finance-app/
├── main.py           → Executar a aplicação
├── tests.py          → Rodar testes
├── examples.py       → Ver exemplos
├── models.py         → Modelos de dados
├── services.py       → Lógica de negócio
├── formatter.py      → Formatação visual
├── README.md         → Documentação principal
├── DEVELOPMENT.md    → Guia técnico
└── PROJECT_SUMMARY.md → Este guia


🚀 COMO EXECUTAR
─────────────────────────────────────────────────────────────────────

Aplicação Principal:
  $ python main.py

Testes:
  $ python tests.py

Exemplos:
  $ python examples.py

Menu (Windows):
  $ run.bat


📊 MENU PRINCIPAL
─────────────────────────────────────────────────────────────────────

1. Ver resumo mensal
   └─ Exibe dashboard com indicadores principais
   
2. Adicionar entrada
   └─ Registra uma receita/renda
   
3. Adicionar saída
   └─ Registra uma despesa
   
4. Ver transações
   └─ Lista todas as transações do mês
   
5. Análise por categoria
   └─ Visualiza entradas e saídas agrupadas
   
6. Mudar período
   └─ Seleciona outro mês/ano para análise
   
7. Maiores transações
   └─ Mostra top 5 entradas e saídas
   
8. Comparativo acumulado
   └─ Saldo acumulado de cada mês do ano


💰 CÁLCULOS PRINCIPAIS
─────────────────────────────────────────────────────────────────────

Saldo = Entradas - Saídas

Percentual de Saída = (Saídas / Entradas) × 100

Taxa de Economia = 100 - Percentual de Saída

Saldo Acumulado = Σ Saldos Mensais


🏗️ ARQUITETURA
─────────────────────────────────────────────────────────────────────

main.py
  ↓ (cria e usa)
FinanceService (services.py)
  ↓ (manipula)
Transacao + Mes (models.py)
  ↓ (formata)
Formatador (formatter.py)


📝 CÓDIGO RÁPIDO
─────────────────────────────────────────────────────────────────────

# Importar e criar serviço
from services import FinanceService
from decimal import Decimal

service = FinanceService()

# Adicionar entrada
service.adicionar_entrada(
    "Salário",
    Decimal("5000.00"),
    2026, 4,  # ano, mês
    "Renda"   # categoria
)

# Adicionar saída
service.adicionar_saida(
    "Aluguel",
    Decimal("1500.00"),
    2026, 4,
    "Aluguel"
)

# Obter resumo
resumo = service.obter_resumo(2026, 4)
print(f"Saldo: {resumo.saldo}")
print(f"Economia: {100 - float(resumo.percentual_saida()):.1f}%")

# Maiores transações
maiores = service.obter_maiores_saidas(2026, 4, 5)
for t in maiores:
    print(f"{t.descricao}: R$ {t.valor}")


📚 CLASSES PRINCIPAIS
─────────────────────────────────────────────────────────────────────

Transacao
├── descricao: str
├── valor: Decimal
├── tipo: TipoTransacao (ENTRADA ou SAIDA)
├── data: datetime
└── categoria: str

Mes
├── ano: int
├── mes: int (1-12)
└── transacoes: List[Transacao]

Resumo
├── total_entradas: Decimal
├── total_saidas: Decimal
├── saldo: Decimal
├── quantidade_transacoes: int
├── entradas_por_categoria: dict
└── saidas_por_categoria: dict

FinanceService
├── criar_mes(ano, mes)
├── adicionar_entrada(...)
├── adicionar_saida(...)
├── obter_resumo(ano, mes)
├── obter_transacoes(ano, mes)
├── obter_maiores_entradas(...)
├── obter_maiores_saidas(...)
└── calcular_saldo_acumulado(...)


🎨 FORMATADOR
─────────────────────────────────────────────────────────────────────

Cores disponíveis:
├── VERDE      ✓ Entradas/Positivo
├── VERMELHO   ✗ Saídas/Negativo
├── AMARELO    ⚠ Atenção
├── AZUL       • Informação
└── CINZA      Desativado

Formatações:
├── valor_formatado(valor)      → R$ 1.234,56
├── titulo(texto)               → Cabeçalho grande
├── tabela_transacoes(...)      → Tabela estruturada
├── tabela_categorias(...)      → Categorias com valores
├── grafico_barras_simples(...) → Gráfico visual
└── cartao(titulo, conteudo)    → Cartão visual


🧪 TESTES
─────────────────────────────────────────────────────────────────────

Executar tudo:
  $ python tests.py -v

Teste específico:
  $ python tests.py TestFinanceService.test_calcular_resumo -v

Cobertura:
├── Validações de dados
├── Cálculos financeiros
├── Operações CRUD
├── Casos extremos
└── Agrupamentos


✅ CHECKLIST
─────────────────────────────────────────────────────────────────────

Lógica:
  [✓] Validações rigorosas
  [✓] Cálculos precisos
  [✓] Tratamento de erros

Cálculos:
  [✓] Saldo (Entradas - Saídas)
  [✓] Percentual de saída
  [✓] Taxa de economia
  [✓] Saldo acumulado

Organização Visual:
  [✓] Cores ANSI
  [✓] Tabelas estruturadas
  [✓] Gráficos de barras
  [✓] Indicadores visuais
  [✓] Alinhamento de valores


📖 DOCUMENTAÇÃO
─────────────────────────────────────────────────────────────────────

Começar:
  1. Leia PROJECT_SUMMARY.md
  2. Execute python main.py
  3. Explore o menu

Aprofundar:
  1. Leia README.md
  2. Execute python examples.py
  3. Estude models.py

Desenvolver:
  1. Leia DEVELOPMENT.md
  2. Explore services.py
  3. Execute python tests.py


💡 DICAS
─────────────────────────────────────────────────────────────────────

1. Use Decimal para valores monetários
   ✓ Decimal("1500.00")
   ✗ 1500.00 (float)

2. Categorize suas despesas
   └─ Facilita análise posterior

3. Verifique o resumo regularmente
   └─ Acompanhe sua saúde financeira

4. Use a análise por categoria
   └─ Identifique maiores gastos

5. Compare meses
   └─ Veja tendências ao longo do tempo


⚡ PROBLEMAS COMUNS
─────────────────────────────────────────────────────────────────────

Erro: "Transação deve ser de MM/AAAA"
  → Verifique se o mês/ano da transação corresponde ao período

Erro: "Valor deve ser positivo"
  → Valores devem ser > 0 (sempre positivos)

Erro: "Descrição não pode estar vazia"
  → Forneça uma descrição não vazia

Erro: "Mês deve estar entre 1 e 12"
  → Use mês entre 1-12


🔒 SEGURANÇA
─────────────────────────────────────────────────────────────────────

Implementado:
  ✓ Validações rigorosas
  ✓ Type safety
  ✓ Imutabilidade onde apropriado

Não implementado (fora do escopo):
  ✗ Autenticação
  ✗ Criptografia
  ✗ Persistência segura


📊 EXEMPLOS RÁPIDOS
─────────────────────────────────────────────────────────────────────

Exemplo 1 - Resumo Completo:
  $ python examples.py → Opção 1

Exemplo 2 - Comparativo Anual:
  $ python examples.py → Opção 2

Exemplo 3 - Análise de Gastos:
  $ python examples.py → Opção 3

Exemplo 4 - Top Transações:
  $ python examples.py → Opção 4

Exemplo 5 - Projeções:
  $ python examples.py → Opção 5


🎯 PRÓXIMOS PASSOS
─────────────────────────────────────────────────────────────────────

Curto Prazo:
  • Adicione suas transações
  • Explore os menus
  • Veja os exemplos

Médio Prazo:
  • Customize categorias
  • Analize padrões de gasto
  • Compare meses

Longo Prazo:
  • Estenda com persistência
  • Integre com sua conta bancária
  • Crie interface web


📞 SUPORTE
─────────────────────────────────────────────────────────────────────

Dúvidas sobre:
  • Usar? → Veja README.md e execute python main.py
  • Código? → Leia DEVELOPMENT.md e consulte docstrings
  • Teste? → Execute python tests.py -v
  • Exemplos? → Execute python examples.py


═════════════════════════════════════════════════════════════════════
Desenvolvido com ❤️ seguindo boas práticas de engenharia de software
═════════════════════════════════════════════════════════════════════

Para começar, execute:
  $ python main.py

""")
