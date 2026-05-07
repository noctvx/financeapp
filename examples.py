"""
Exemplos de Uso Avançado
Como usar a aplicação de forma programática
"""

from decimal import Decimal
from datetime import datetime
from services import FinanceService
from models import TipoTransacao
from formatter import Formatador


def exemplo_1_relatorio_completo():
    """
    Exemplo 1: Gerar um relatório completo de um mês
    """
    print(Formatador.titulo("EXEMPLO 1: RELATÓRIO COMPLETO"))
    
    service = FinanceService()
    
    # Adicionar transações
    service.adicionar_entrada("Salário", Decimal("5000.00"), 2026, 4, "Renda")
    service.adicionar_entrada("Freelance", Decimal("800.00"), 2026, 4, "Renda Extra")
    
    service.adicionar_saida("Aluguel", Decimal("1500.00"), 2026, 4, "Aluguel")
    service.adicionar_saida("Supermercado", Decimal("450.00"), 2026, 4, "Alimentação")
    service.adicionar_saida("Restaurante", Decimal("120.00"), 2026, 4, "Alimentação")
    service.adicionar_saida("Uber", Decimal("280.00"), 2026, 4, "Transporte")
    
    # Obter resumo
    resumo = service.obter_resumo(2026, 4)
    
    # Exibir resumo
    print(Formatador.resumo_visual("Abril/2026", resumo))
    
    # Análise por categoria
    print(Formatador.tabela_categorias(
        resumo.entradas_por_categoria,
        TipoTransacao.ENTRADA,
        "ENTRADAS POR CATEGORIA"
    ))
    
    print(Formatador.tabela_categorias(
        resumo.saidas_por_categoria,
        TipoTransacao.SAIDA,
        "SAÍDAS POR CATEGORIA"
    ))


def exemplo_2_comparativo_anual():
    """
    Exemplo 2: Comparativo de saldos ao longo do ano
    """
    print(Formatador.titulo("EXEMPLO 2: COMPARATIVO ANUAL"))
    
    service = FinanceService()
    
    # Simular 12 meses
    meses_dados = [
        ("Janeiro", 5000, 3200),
        ("Fevereiro", 5000, 3500),
        ("Março", 5500, 3100),
        ("Abril", 5000, 3800),
        ("Maio", 5200, 3300),
        ("Junho", 5000, 3600),
        ("Julho", 5000, 3400),
        ("Agosto", 5300, 3700),
        ("Setembro", 5100, 3200),
        ("Outubro", 5000, 3900),
        ("Novembro", 5500, 3300),
        ("Dezembro", 6000, 4200),
    ]
    
    print("\nAdicionando dados para todos os meses...\n")
    
    saldos_mensais = {}
    saldo_acumulado = Decimal(0)
    
    for mes_num, (mes_nome, entrada, saida) in enumerate(meses_dados, 1):
        service.adicionar_entrada("Salário", Decimal(str(entrada)), 2026, mes_num)
        service.adicionar_saida("Despesas", Decimal(str(saida)), 2026, mes_num)
        
        resumo = service.obter_resumo(2026, mes_num)
        saldos_mensais[mes_nome] = resumo.saldo
        saldo_acumulado += resumo.saldo
    
    # Exibir gráfico
    print(Formatador.NEGRITO + "SALDOS MENSAIS" + Formatador.RESET)
    print(Formatador.linha_separadora())
    
    for mes_nome, saldo in saldos_mensais.items():
        cor = Formatador.VERDE if saldo >= 0 else Formatador.VERMELHO
        valor_fmt = Formatador.valor_formatado(saldo)
        tamanho_barra = int(abs(saldo) / 50)
        barra = "█" * tamanho_barra
        
        print(f"  {mes_nome:<15} {cor}{barra:<30}{Formatador.RESET} {valor_fmt}")
    
    print(Formatador.linha_separadora())
    print(f"\n  Saldo Acumulado Anual: {Formatador.valor_formatado(saldo_acumulado)}")
    print(f"  Média Mensal: {Formatador.valor_formatado(saldo_acumulado / 12)}")


def exemplo_3_analise_gastos():
    """
    Exemplo 3: Análise detalhada de gastos por categoria
    """
    print(Formatador.titulo("EXEMPLO 3: ANÁLISE DE GASTOS"))
    
    service = FinanceService()
    
    # Adicionar categorias variadas
    categorias_saida = {
        "Aluguel": 1500,
        "Alimentação": 600,
        "Transporte": 350,
        "Lazer": 400,
        "Saúde": 250,
        "Educação": 200,
        "Assinaturas": 100,
        "Compras": 300,
    }
    
    for categoria, valor in categorias_saida.items():
        service.adicionar_saida(
            f"Despesa - {categoria}",
            Decimal(str(valor)),
            2026, 4,
            categoria
        )
    
    service.adicionar_entrada("Renda", Decimal("5000.00"), 2026, 4, "Renda")
    
    resumo = service.obter_resumo(2026, 4)
    
    # Exibir análise
    print(f"\nTotal de Gastos: {Formatador.valor_formatado(resumo.total_saidas)}")
    print(f"Total de Renda: {Formatador.valor_formatado(resumo.total_entradas)}")
    print(f"Percentual de Gastos: {resumo.percentual_saida():.1f}%\n")
    
    # Gráfico de distribuição
    print(Formatador.NEGRITO + "DISTRIBUIÇÃO DE GASTOS" + Formatador.RESET)
    print(Formatador.linha_separadora())
    
    saidas_ordenadas = sorted(
        resumo.saidas_por_categoria.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    for categoria, valor in saidas_ordenadas:
        percentual = (valor / resumo.total_saidas) * 100
        tamanho_barra = int(percentual / 2)  # Escala de 0-50
        barra = "█" * tamanho_barra
        
        print(f"  {categoria:<15} {barra:<30} {percentual:5.1f}% {Formatador.valor_formatado(valor)}")
    
    print(Formatador.linha_separadora())


def exemplo_4_maiores_transacoes():
    """
    Exemplo 4: Identificar maiores entradas e saídas
    """
    print(Formatador.titulo("EXEMPLO 4: TOP TRANSAÇÕES"))
    
    service = FinanceService()
    
    # Adicionar múltiplas transações
    entradas = [
        ("Salário Abril", 4500),
        ("Bônus", 1000),
        ("Freelance Projeto A", 800),
        ("Freelance Projeto B", 600),
        ("Venda de Itens", 200),
    ]
    
    saidas = [
        ("Aluguel", 1800),
        ("Supermercado", 400),
        ("Restaurante", 150),
        ("Cinema", 80),
        ("Uber", 200),
        ("Roupas", 350),
        ("Livros", 120),
        ("Eletrônicos", 500),
    ]
    
    for descricao, valor in entradas:
        service.adicionar_entrada(descricao, Decimal(str(valor)), 2026, 4)
    
    for descricao, valor in saidas:
        service.adicionar_saida(descricao, Decimal(str(valor)), 2026, 4)
    
    # Obter maiores
    maiores_entradas = service.obter_maiores_entradas(2026, 4, 3)
    maiores_saidas = service.obter_maiores_saidas(2026, 4, 3)
    
    print(f"\n{Formatador.VERDE}{'TOP 3 ENTRADAS':<40}{Formatador.RESET}")
    print(Formatador.linha_separadora())
    for i, t in enumerate(maiores_entradas, 1):
        print(f"  {i}. {t.descricao:<35} {Formatador.valor_formatado(t.valor)}")
    
    print(f"\n{Formatador.VERMELHO}{'TOP 3 SAÍDAS':<40}{Formatador.RESET}")
    print(Formatador.linha_separadora())
    for i, t in enumerate(maiores_saidas, 1):
        print(f"  {i}. {t.descricao:<35} {Formatador.valor_formatado(t.valor)}")


def exemplo_5_projecoes():
    """
    Exemplo 5: Projeções e indicadores
    """
    print(Formatador.titulo("EXEMPLO 5: PROJEÇÕES"))
    
    service = FinanceService()
    
    # Adicionar dados de 3 meses
    print("\nCarregando dados dos últimos 3 meses...\n")
    
    dados_meses = [
        (4, [("Salário", 5000, "entrada")], [("Aluguel", 1500, "saida"), ("Outros", 1800, "saida")]),
        (5, [("Salário", 5000, "entrada")], [("Aluguel", 1500, "saida"), ("Outros", 2000, "saida")]),
        (6, [("Salário", 5000, "entrada")], [("Aluguel", 1500, "saida"), ("Outros", 1700, "saida")]),
    ]
    
    saldos = {}
    
    for mes, entradas, saidas in dados_meses:
        for desc, valor, _ in entradas:
            service.adicionar_entrada(desc, Decimal(str(valor)), 2026, mes)
        
        for desc, valor, _ in saidas:
            service.adicionar_saida(desc, Decimal(str(valor)), 2026, mes)
        
        resumo = service.obter_resumo(2026, mes)
        saldos[mes] = resumo.saldo
    
    # Calcular média
    media_saldo = sum(saldos.values()) / len(saldos)
    
    print("HISTÓRICO RECENTE")
    print(Formatador.linha_separadora())
    for mes, saldo in saldos.items():
        nomes_meses = ["", "", "", "", "Abril", "Maio", "Junho"]
        print(f"  {nomes_meses[mes]:<10} {Formatador.valor_formatado(saldo)}")
    
    print(Formatador.linha_separadora())
    print(f"\n  Média dos últimos 3 meses: {Formatador.valor_formatado(media_saldo)}")
    print(f"  Projeção para Julho (média): {Formatador.valor_formatado(media_saldo)}")
    
    # Sugestão
    economia_anual = media_saldo * 12
    print(f"\n  Se mantiver essa média:")
    print(f"  • Economia anual projetada: {Formatador.valor_formatado(economia_anual)}")


def main():
    """Executa todos os exemplos."""
    exemplos = [
        ("1", "Relatório Completo", exemplo_1_relatorio_completo),
        ("2", "Comparativo Anual", exemplo_2_comparativo_anual),
        ("3", "Análise de Gastos", exemplo_3_analise_gastos),
        ("4", "Maiores Transações", exemplo_4_maiores_transacoes),
        ("5", "Projeções", exemplo_5_projecoes),
    ]
    
    while True:
        print(Formatador.titulo("EXEMPLOS DE USO"))
        
        for num, titulo, _ in exemplos:
            print(f"  {num}. {titulo}")
        print("  0. Sair\n")
        
        opcao = input("Escolha um exemplo: ").strip()
        
        for num, _, funcao in exemplos:
            if opcao == num:
                print("\n")
                funcao()
                input("\nPressione ENTER para continuar...")
                break
        
        if opcao == "0":
            print(Formatador.titulo("Até logo! 👋"))
            break


if __name__ == "__main__":
    main()
