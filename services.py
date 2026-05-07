"""
Serviços e lógica de negócio para o controle financeiro.
"""

from decimal import Decimal
from typing import List, Dict
from datetime import datetime
from models import Transacao, Mes, Resumo, TipoTransacao


class FinanceService:
    """
    Serviço de gerenciamento financeiro.
    Centraliza toda a lógica de cálculos e operações.
    """
    
    def __init__(self):
        self.meses: Dict[tuple, Mes] = {}  # chave: (ano, mês)
    
    def criar_mes(self, ano: int, mes: int) -> Mes:
        """Cria ou retorna um mês existente."""
        chave = (ano, mes)
        if chave not in self.meses:
            self.meses[chave] = Mes(ano, mes)
        return self.meses[chave]
    
    def adicionar_entrada(
        self, 
        descricao: str, 
        valor: Decimal, 
        ano: int, 
        mes: int,
        categoria: str = "Renda"
    ) -> Transacao:
        """Adiciona uma entrada (receita) ao mês especificado."""
        mes_obj = self.criar_mes(ano, mes)
        
        # Criar transação com data no último dia do mês
        data = datetime(ano, mes, self._ultimo_dia_mes(ano, mes))
        
        transacao = Transacao(
            descricao=descricao,
            valor=Decimal(str(valor)),
            tipo=TipoTransacao.ENTRADA,
            data=data,
            categoria=categoria
        )
        
        mes_obj.adicionar_transacao(transacao)
        return transacao
    
    def adicionar_saida(
        self, 
        descricao: str, 
        valor: Decimal, 
        ano: int, 
        mes: int,
        categoria: str = "Outros"
    ) -> Transacao:
        """Adiciona uma saída (despesa) ao mês especificado."""
        mes_obj = self.criar_mes(ano, mes)
        
        # Criar transação com data no último dia do mês
        data = datetime(ano, mes, self._ultimo_dia_mes(ano, mes))
        
        transacao = Transacao(
            descricao=descricao,
            valor=Decimal(str(valor)),
            tipo=TipoTransacao.SAIDA,
            data=data,
            categoria=categoria
        )
        
        mes_obj.adicionar_transacao(transacao)
        return transacao
    
    def obter_resumo(self, ano: int, mes: int) -> Resumo:
        """Calcula o resumo financeiro de um mês."""
        mes_obj = self.criar_mes(ano, mes)
        
        total_entradas = Decimal(0)
        total_saidas = Decimal(0)
        entradas_por_categoria: Dict[str, Decimal] = {}
        saidas_por_categoria: Dict[str, Decimal] = {}
        
        for transacao in mes_obj.transacoes:
            if transacao.tipo == TipoTransacao.ENTRADA:
                total_entradas += transacao.valor
                categoria = transacao.categoria
                entradas_por_categoria[categoria] = (
                    entradas_por_categoria.get(categoria, Decimal(0)) + transacao.valor
                )
            else:  # SAIDA
                total_saidas += transacao.valor
                categoria = transacao.categoria
                saidas_por_categoria[categoria] = (
                    saidas_por_categoria.get(categoria, Decimal(0)) + transacao.valor
                )
        
        saldo = total_entradas - total_saidas
        
        return Resumo(
            total_entradas=total_entradas,
            total_saidas=total_saidas,
            saldo=saldo,
            quantidade_transacoes=len(mes_obj.transacoes),
            entradas_por_categoria=entradas_por_categoria,
            saidas_por_categoria=saidas_por_categoria
        )
    
    def obter_transacoes(self, ano: int, mes: int) -> List[Transacao]:
        """Retorna todas as transações de um mês."""
        mes_obj = self.criar_mes(ano, mes)
        return sorted(
            mes_obj.transacoes,
            key=lambda t: t.data,
            reverse=True
        )
    
    def obter_transacoes_por_categoria(
        self, 
        ano: int, 
        mes: int,
        tipo: TipoTransacao
    ) -> Dict[str, List[Transacao]]:
        """Retorna transações agrupadas por categoria."""
        transacoes = self.obter_transacoes(ano, mes)
        resultado: Dict[str, List[Transacao]] = {}
        
        for transacao in transacoes:
            if transacao.tipo == tipo:
                categoria = transacao.categoria
                if categoria not in resultado:
                    resultado[categoria] = []
                resultado[categoria].append(transacao)
        
        return resultado
    
    def calcular_saldo_acumulado(
        self, 
        ano: int, 
        mes_inicio: int, 
        mes_fim: int
    ) -> Dict[int, Decimal]:
        """Calcula saldo acumulado mês a mês."""
        saldos = {}
        saldo_acumulado = Decimal(0)
        
        for mes in range(mes_inicio, mes_fim + 1):
            if mes > 12:
                break
            resumo = self.obter_resumo(ano, mes)
            saldo_acumulado += resumo.saldo
            saldos[mes] = saldo_acumulado
        
        return saldos
    
    @staticmethod
    def _ultimo_dia_mes(ano: int, mes: int) -> int:
        """Retorna o último dia do mês."""
        if mes == 12:
            return 31
        from datetime import datetime, timedelta
        primeiro_proximo = datetime(ano, mes + 1, 1)
        ultimo_dia = (primeiro_proximo - timedelta(days=1)).day
        return ultimo_dia
    
    def obter_maiores_saidas(
        self, 
        ano: int, 
        mes: int,
        limite: int = 5
    ) -> List[Transacao]:
        """Retorna as maiores saídas do mês."""
        transacoes = self.obter_transacoes(ano, mes)
        saidas = [t for t in transacoes if t.tipo == TipoTransacao.SAIDA]
        saidas.sort(key=lambda t: t.valor, reverse=True)
        return saidas[:limite]
    
    def obter_maiores_entradas(
        self, 
        ano: int, 
        mes: int,
        limite: int = 5
    ) -> List[Transacao]:
        """Retorna as maiores entradas do mês."""
        transacoes = self.obter_transacoes(ano, mes)
        entradas = [t for t in transacoes if t.tipo == TipoTransacao.ENTRADA]
        entradas.sort(key=lambda t: t.valor, reverse=True)
        return entradas[:limite]
