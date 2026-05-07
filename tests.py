"""
Testes unitários para a aplicação de controle financeiro.
Demonstra qualidade e confiabilidade do código.
"""

import unittest
from decimal import Decimal
from datetime import datetime
from models import Transacao, Mes, Resumo, TipoTransacao
from services import FinanceService


class TestTransacao(unittest.TestCase):
    """Testes para a classe Transacao."""
    
    def test_criar_transacao_valida(self):
        """Testa criação de uma transação válida."""
        transacao = Transacao(
            descricao="Salário",
            valor=Decimal("5000.00"),
            tipo=TipoTransacao.ENTRADA,
            data=datetime(2026, 4, 30),
            categoria="Renda"
        )
        self.assertEqual(transacao.descricao, "Salário")
        self.assertEqual(transacao.valor, Decimal("5000.00"))
        self.assertEqual(transacao.tipo, TipoTransacao.ENTRADA)
    
    def test_transacao_valor_negativo(self):
        """Testa que transação não aceita valor negativo."""
        with self.assertRaises(ValueError):
            Transacao(
                descricao="Teste",
                valor=Decimal("-100.00"),
                tipo=TipoTransacao.ENTRADA,
                data=datetime(2026, 4, 30)
            )
    
    def test_transacao_valor_zero(self):
        """Testa que transação não aceita valor zero."""
        with self.assertRaises(ValueError):
            Transacao(
                descricao="Teste",
                valor=Decimal("0"),
                tipo=TipoTransacao.ENTRADA,
                data=datetime(2026, 4, 30)
            )
    
    def test_transacao_descricao_vazia(self):
        """Testa que transação não aceita descrição vazia."""
        with self.assertRaises(ValueError):
            Transacao(
                descricao="",
                valor=Decimal("100.00"),
                tipo=TipoTransacao.ENTRADA,
                data=datetime(2026, 4, 30)
            )


class TestMes(unittest.TestCase):
    """Testes para a classe Mes."""
    
    def test_criar_mes_valido(self):
        """Testa criação de um mês válido."""
        mes = Mes(ano=2026, mes=4)
        self.assertEqual(mes.ano, 2026)
        self.assertEqual(mes.mes, 4)
    
    def test_mes_invalido(self):
        """Testa que mês inválido gera erro."""
        with self.assertRaises(ValueError):
            Mes(ano=2026, mes=13)
        
        with self.assertRaises(ValueError):
            Mes(ano=2026, mes=0)
    
    def test_adicionar_transacao(self):
        """Testa adicionar transação ao mês."""
        mes = Mes(ano=2026, mes=4)
        transacao = Transacao(
            descricao="Salário",
            valor=Decimal("5000.00"),
            tipo=TipoTransacao.ENTRADA,
            data=datetime(2026, 4, 30)
        )
        
        mes.adicionar_transacao(transacao)
        self.assertEqual(len(mes.transacoes), 1)
    
    def test_adicionar_transacao_mes_incorreto(self):
        """Testa que não pode adicionar transação de outro mês."""
        mes = Mes(ano=2026, mes=4)
        transacao = Transacao(
            descricao="Salário",
            valor=Decimal("5000.00"),
            tipo=TipoTransacao.ENTRADA,
            data=datetime(2026, 5, 30)  # Maio, não Abril
        )
        
        with self.assertRaises(ValueError):
            mes.adicionar_transacao(transacao)


class TestFinanceService(unittest.TestCase):
    """Testes para o serviço de finança."""
    
    def setUp(self):
        """Configura o teste."""
        self.service = FinanceService()
    
    def test_criar_mes(self):
        """Testa criação de um mês via serviço."""
        mes = self.service.criar_mes(2026, 4)
        self.assertIsNotNone(mes)
        self.assertEqual(mes.ano, 2026)
        self.assertEqual(mes.mes, 4)
    
    def test_adicionar_entrada(self):
        """Testa adição de entrada."""
        transacao = self.service.adicionar_entrada(
            descricao="Salário",
            valor=Decimal("5000.00"),
            ano=2026,
            mes=4
        )
        
        self.assertEqual(transacao.tipo, TipoTransacao.ENTRADA)
        self.assertEqual(transacao.valor, Decimal("5000.00"))
    
    def test_adicionar_saida(self):
        """Testa adição de saída."""
        transacao = self.service.adicionar_saida(
            descricao="Aluguel",
            valor=Decimal("1500.00"),
            ano=2026,
            mes=4
        )
        
        self.assertEqual(transacao.tipo, TipoTransacao.SAIDA)
        self.assertEqual(transacao.valor, Decimal("1500.00"))
    
    def test_calcular_resumo(self):
        """Testa cálculo do resumo mensal."""
        self.service.adicionar_entrada("Salário", Decimal("5000.00"), 2026, 4)
        self.service.adicionar_saida("Aluguel", Decimal("1500.00"), 2026, 4)
        self.service.adicionar_saida("Alimentação", Decimal("800.00"), 2026, 4)
        
        resumo = self.service.obter_resumo(2026, 4)
        
        self.assertEqual(resumo.total_entradas, Decimal("5000.00"))
        self.assertEqual(resumo.total_saidas, Decimal("2300.00"))
        self.assertEqual(resumo.saldo, Decimal("2700.00"))
        self.assertEqual(resumo.quantidade_transacoes, 3)
    
    def test_resumo_saldo_negativo(self):
        """Testa cálculo quando saldo é negativo."""
        self.service.adicionar_entrada("Renda", Decimal("2000.00"), 2026, 4)
        self.service.adicionar_saida("Despesa", Decimal("3000.00"), 2026, 4)
        
        resumo = self.service.obter_resumo(2026, 4)
        
        self.assertLess(resumo.saldo, 0)
        self.assertEqual(resumo.saldo, Decimal("-1000.00"))
    
    def test_percentual_saida(self):
        """Testa cálculo do percentual de saída."""
        self.service.adicionar_entrada("Salário", Decimal("1000.00"), 2026, 4)
        self.service.adicionar_saida("Despesa", Decimal("500.00"), 2026, 4)
        
        resumo = self.service.obter_resumo(2026, 4)
        
        self.assertEqual(resumo.percentual_saida(), Decimal("50"))
    
    def test_maiores_saidas(self):
        """Testa obtenção das maiores saídas."""
        self.service.adicionar_saida("Aluguel", Decimal("1500.00"), 2026, 4)
        self.service.adicionar_saida("Alimentação", Decimal("300.00"), 2026, 4)
        self.service.adicionar_saida("Transporte", Decimal("200.00"), 2026, 4)
        
        maiores = self.service.obter_maiores_saidas(2026, 4, 2)
        
        self.assertEqual(len(maiores), 2)
        self.assertEqual(maiores[0].valor, Decimal("1500.00"))
        self.assertEqual(maiores[1].valor, Decimal("300.00"))
    
    def test_transacoes_por_categoria(self):
        """Testa agrupamento por categoria."""
        self.service.adicionar_entrada("Salário", Decimal("5000.00"), 2026, 4, "Renda")
        self.service.adicionar_entrada("Freelance", Decimal("800.00"), 2026, 4, "Renda Extra")
        
        por_categoria = self.service.obter_transacoes_por_categoria(2026, 4, TipoTransacao.ENTRADA)
        
        self.assertEqual(len(por_categoria), 2)
        self.assertIn("Renda", por_categoria)
        self.assertIn("Renda Extra", por_categoria)
    
    def test_saldo_acumulado(self):
        """Testa cálculo de saldo acumulado."""
        # Abril
        self.service.adicionar_entrada("Renda", Decimal("5000.00"), 2026, 4)
        self.service.adicionar_saida("Despesa", Decimal("2000.00"), 2026, 4)
        
        # Maio
        self.service.adicionar_entrada("Renda", Decimal("5000.00"), 2026, 5)
        self.service.adicionar_saida("Despesa", Decimal("1500.00"), 2026, 5)
        
        saldos = self.service.calcular_saldo_acumulado(2026, 4, 5)
        
        self.assertEqual(saldos[4], Decimal("3000.00"))
        self.assertEqual(saldos[5], Decimal("6500.00"))


class TestResumo(unittest.TestCase):
    """Testes para a classe Resumo."""
    
    def test_percentual_saida_com_entradas(self):
        """Testa cálculo de percentual quando há entradas."""
        resumo = Resumo(
            total_entradas=Decimal("1000.00"),
            total_saidas=Decimal("500.00"),
            saldo=Decimal("500.00"),
            quantidade_transacoes=2
        )
        
        self.assertEqual(resumo.percentual_saida(), Decimal("50"))
    
    def test_percentual_saida_sem_entradas(self):
        """Testa percentual quando não há entradas."""
        resumo = Resumo(
            total_entradas=Decimal("0"),
            total_saidas=Decimal("100.00"),
            saldo=Decimal("-100.00"),
            quantidade_transacoes=1
        )
        
        self.assertEqual(resumo.percentual_saida(), Decimal("0"))


def run_tests():
    """Executa todos os testes."""
    unittest.main(verbosity=2)


if __name__ == "__main__":
    run_tests()
