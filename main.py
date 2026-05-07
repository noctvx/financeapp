"""
Aplicação de Controle Financeiro
Inspirado em arquitetura de código do Nubank
"""

from decimal import Decimal
from datetime import datetime
from typing import Optional
from services import FinanceService
from models import TipoTransacao
from formatter import Formatador


class FinanceApp:
    """Aplicação principal de controle financeiro."""
    
    def __init__(self):
        self.service = FinanceService()
        self.ano_atual = datetime.now().year
        self.mes_atual = datetime.now().month
    
    def exibir_menu_principal(self) -> None:
        """Exibe o menu principal."""
        while True:
            print(Formatador.titulo("CONTROLE FINANCEIRO PESSOAL"))
            print(f"Período: {self._nome_mes(self.mes_atual)}/{self.ano_atual}\n")
            print("  1. Ver resumo mensal")
            print("  2. Adicionar entrada (receita)")
            print("  3. Adicionar saída (despesa)")
            print("  4. Ver transações")
            print("  5. Análise por categoria")
            print("  6. Mudar período")
            print("  7. Maiores transações")
            print("  8. Comparativo acumulado")
            print("  0. Sair\n")
            
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == "1":
                self.exibir_resumo()
            elif opcao == "2":
                self.adicionar_entrada()
            elif opcao == "3":
                self.adicionar_saida()
            elif opcao == "4":
                self.exibir_transacoes()
            elif opcao == "5":
                self.analisar_categorias()
            elif opcao == "6":
                self.mudar_periodo()
            elif opcao == "7":
                self.maiores_transacoes()
            elif opcao == "8":
                self.comparativo_acumulado()
            elif opcao == "0":
                print(Formatador.titulo("Até logo! 👋"))
                break
            else:
                print(f"{Formatador.VERMELHO}Opção inválida!{Formatador.RESET}\n")
            
            input("\nPressione ENTER para continuar...")
    
    def exibir_resumo(self) -> None:
        """Exibe o resumo financeiro do mês."""
        resumo = self.service.obter_resumo(self.ano_atual, self.mes_atual)
        print(Formatador.resumo_visual(
            f"{self._nome_mes(self.mes_atual)}/{self.ano_atual}",
            resumo
        ))
        
        # Análise de saúde financeira
        print(f"\n{Formatador.NEGRITO}ANÁLISE DE SAÚDE FINANCEIRA{Formatador.RESET}\n")
        
        if resumo.saldo > 0:
            saude = f"{Formatador.VERDE}✓ Positivo{Formatador.RESET}"
            mensagem = "Você está com saldo positivo! Continue economizando."
        elif resumo.saldo == 0:
            saude = f"{Formatador.AMARELO}⚠ Equilibrado{Formatador.RESET}"
            mensagem = "Você fechou o mês no azul. Cuidado com as despesas!"
        else:
            saude = f"{Formatador.VERMELHO}✗ Negativo{Formatador.RESET}"
            mensagem = "Você gastou mais do que ganhou. Revise seus gastos!"
        
        print(f"  Status: {saude}")
        print(f"  Mensagem: {mensagem}")
        
        # Percentual de economia
        if resumo.total_entradas > 0:
            taxa_economia = 100 - float(resumo.percentual_saida())
            print(f"  Taxa de economia: {Formatador.AZUL}{taxa_economia:.1f}%{Formatador.RESET}")
    
    def adicionar_entrada(self) -> None:
        """Adiciona uma entrada (receita)."""
        print(Formatador.titulo("ADICIONAR ENTRADA"))
        
        descricao = input("Descrição (ex: Salário): ").strip()
        if not descricao:
            print(f"{Formatador.VERMELHO}Descrição não pode estar vazia!{Formatador.RESET}")
            return
        
        try:
            valor = Decimal(input("Valor (ex: 3500.00): ").strip().replace(",", "."))
            if valor <= 0:
                raise ValueError()
        except:
            print(f"{Formatador.VERMELHO}Valor inválido!{Formatador.RESET}")
            return
        
        categoria = input("Categoria [Renda]: ").strip() or "Renda"
        
        try:
            self.service.adicionar_entrada(
                descricao=descricao,
                valor=valor,
                ano=self.ano_atual,
                mes=self.mes_atual,
                categoria=categoria
            )
            print(f"{Formatador.VERDE}✓ Entrada adicionada com sucesso!{Formatador.RESET}")
        except Exception as e:
            print(f"{Formatador.VERMELHO}Erro: {str(e)}{Formatador.RESET}")
    
    def adicionar_saida(self) -> None:
        """Adiciona uma saída (despesa)."""
        print(Formatador.titulo("ADICIONAR SAÍDA"))
        
        descricao = input("Descrição (ex: Aluguel): ").strip()
        if not descricao:
            print(f"{Formatador.VERMELHO}Descrição não pode estar vazia!{Formatador.RESET}")
            return
        
        try:
            valor = Decimal(input("Valor (ex: 1200.00): ").strip().replace(",", "."))
            if valor <= 0:
                raise ValueError()
        except:
            print(f"{Formatador.VERMELHO}Valor inválido!{Formatador.RESET}")
            return
        
        print("\nCategorias sugeridas:")
        categorias_padrao = ["Aluguel", "Alimentação", "Transporte", "Lazer", 
                            "Saúde", "Educação", "Assinaturas", "Outro"]
        for i, cat in enumerate(categorias_padrao, 1):
            print(f"  {i}. {cat}")
        
        escolha = input("\nEscolha uma categoria ou digite outra [Outro]: ").strip()
        
        if escolha.isdigit() and 1 <= int(escolha) <= len(categorias_padrao):
            categoria = categorias_padrao[int(escolha) - 1]
        else:
            categoria = escolha or "Outro"
        
        try:
            self.service.adicionar_saida(
                descricao=descricao,
                valor=valor,
                ano=self.ano_atual,
                mes=self.mes_atual,
                categoria=categoria
            )
            print(f"{Formatador.VERDE}✓ Saída adicionada com sucesso!{Formatador.RESET}")
        except Exception as e:
            print(f"{Formatador.VERMELHO}Erro: {str(e)}{Formatador.RESET}")
    
    def exibir_transacoes(self) -> None:
        """Exibe todas as transações do mês."""
        transacoes = self.service.obter_transacoes(self.ano_atual, self.mes_atual)
        
        if not transacoes:
            print(f"{Formatador.CINZA}Nenhuma transação neste período.{Formatador.RESET}")
            return
        
        print(Formatador.tabela_transacoes(transacoes, 
            f"TRANSAÇÕES - {self._nome_mes(self.mes_atual)}/{self.ano_atual}"))
    
    def analisar_categorias(self) -> None:
        """Analisa gastos e receitas por categoria."""
        print(Formatador.titulo("ANÁLISE POR CATEGORIA"))
        
        resumo = self.service.obter_resumo(self.ano_atual, self.mes_atual)
        
        # Entradas por categoria
        if resumo.entradas_por_categoria:
            print(Formatador.tabela_categorias(
                resumo.entradas_por_categoria,
                TipoTransacao.ENTRADA,
                "ENTRADAS POR CATEGORIA"
            ))
            print(Formatador.grafico_barras_simples(resumo.entradas_por_categoria))
        
        # Saídas por categoria
        if resumo.saidas_por_categoria:
            print(Formatador.tabela_categorias(
                resumo.saidas_por_categoria,
                TipoTransacao.SAIDA,
                "SAÍDAS POR CATEGORIA"
            ))
            print(Formatador.grafico_barras_simples(resumo.saidas_por_categoria))
    
    def maiores_transacoes(self) -> None:
        """Exibe as maiores entradas e saídas do mês."""
        print(Formatador.titulo("TOP 5 MAIORES TRANSAÇÕES"))
        
        maiores_entradas = self.service.obter_maiores_entradas(
            self.ano_atual, self.mes_atual, 5
        )
        maiores_saidas = self.service.obter_maiores_saidas(
            self.ano_atual, self.mes_atual, 5
        )
        
        if maiores_entradas:
            print(f"{Formatador.NEGRITO}MAIORES ENTRADAS{Formatador.RESET}\n")
            for i, t in enumerate(maiores_entradas, 1):
                print(f"  {i}. {Formatador.VERDE}+{Formatador.RESET} "
                      f"{Formatador.valor_formatado(t.valor):<15} {t.descricao}")
        
        if maiores_saidas:
            print(f"\n{Formatador.NEGRITO}MAIORES SAÍDAS{Formatador.RESET}\n")
            for i, t in enumerate(maiores_saidas, 1):
                print(f"  {i}. {Formatador.VERMELHO}-{Formatador.RESET} "
                      f"{Formatador.valor_formatado(t.valor):<15} {t.descricao}")
    
    def comparativo_acumulado(self) -> None:
        """Mostra o saldo acumulado ao longo dos meses."""
        print(Formatador.titulo("SALDO ACUMULADO - ANO ATÉ AGORA"))
        
        saldos = self.service.calcular_saldo_acumulado(
            self.ano_atual, 1, self.mes_atual
        )
        
        if not saldos:
            print(f"{Formatador.CINZA}Sem dados para exibir.{Formatador.RESET}")
            return
        
        for mes, saldo in saldos.items():
            cor = Formatador.VERDE if saldo >= 0 else Formatador.VERMELHO
            barra_tamanho = int(abs(saldo) / 100)
            barra = "█" * min(barra_tamanho, 40)
            valor_fmt = Formatador.valor_formatado(saldo)
            
            print(f"  {self._nome_mes(mes):<15} {cor}{barra:<40}{Formatador.RESET} {valor_fmt}")
    
    def mudar_periodo(self) -> None:
        """Permite mudar o período analisado."""
        print(Formatador.titulo("ALTERAR PERÍODO"))
        
        try:
            mes = int(input(f"Mês (1-12) [atual: {self.mes_atual}]: ") or self.mes_atual)
            ano = int(input(f"Ano [atual: {self.ano_atual}]: ") or self.ano_atual)
            
            if 1 <= mes <= 12 and ano >= 2000:
                self.mes_atual = mes
                self.ano_atual = ano
                print(f"{Formatador.VERDE}✓ Período alterado para "
                      f"{self._nome_mes(self.mes_atual)}/{self.ano_atual}{Formatador.RESET}")
            else:
                print(f"{Formatador.VERMELHO}Período inválido!{Formatador.RESET}")
        except ValueError:
            print(f"{Formatador.VERMELHO}Entrada inválida!{Formatador.RESET}")
    
    @staticmethod
    def _nome_mes(mes: int) -> str:
        """Retorna o nome do mês."""
        nomes = [
            "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
            "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
        ]
        return nomes[mes - 1] if 1 <= mes <= 12 else "Inválido"


def main():
    """Função principal."""
    try:
        app = FinanceApp()
        
        # Adicionar alguns dados de exemplo
        print(f"{Formatador.AZUL}Carregando aplicação...{Formatador.RESET}")
        _adicionar_dados_exemplo(app.service)
        
        app.exibir_menu_principal()
    except KeyboardInterrupt:
        print(f"\n{Formatador.AMARELO}Aplicação interrompida pelo usuário.{Formatador.RESET}")
    except Exception as e:
        print(f"{Formatador.VERMELHO}Erro: {str(e)}{Formatador.RESET}")


def _adicionar_dados_exemplo(service: FinanceService) -> None:
    """Adiciona dados de exemplo para demonstração."""
    ano = datetime.now().year
    mes = datetime.now().month
    
    # Entradas
    service.adicionar_entrada("Salário", Decimal("4500.00"), ano, mes, "Renda")
    service.adicionar_entrada("Freelance", Decimal("800.00"), ano, mes, "Renda Extra")
    service.adicionar_entrada("Devoluções", Decimal("150.00"), ano, mes, "Reembolso")
    
    # Saídas
    service.adicionar_saida("Aluguel", Decimal("1800.00"), ano, mes, "Aluguel")
    service.adicionar_saida("Alimentação - Supermercado", Decimal("450.00"), ano, mes, "Alimentação")
    service.adicionar_saida("Restaurante", Decimal("120.00"), ano, mes, "Alimentação")
    service.adicionar_saida("Uber/Táxi", Decimal("280.00"), ano, mes, "Transporte")
    service.adicionar_saida("Conta de Luz", Decimal("200.00"), ano, mes, "Utilidades")
    service.adicionar_saida("Internet", Decimal("120.00"), ano, mes, "Utilidades")
    service.adicionar_saida("Academia", Decimal("100.00"), ano, mes, "Saúde")
    service.adicionar_saida("Streaming (Netflix)", Decimal("50.00"), ano, mes, "Assinaturas")
    service.adicionar_saida("Streaming (Spotify)", Decimal("15.00"), ano, mes, "Assinaturas")
    service.adicionar_saida("Compras Online", Decimal("350.00"), ano, mes, "Lazer")


if __name__ == "__main__":
    main()
