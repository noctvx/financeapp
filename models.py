"""
Modelos de domínio para o controle financeiro.
Inspirado em arquitetura limpa e práticas do Nubank.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional
from decimal import Decimal


class TipoTransacao(Enum):
    """Tipos de transação suportados."""
    ENTRADA = "entrada"
    SAIDA = "saída"


@dataclass
class Transacao:
    """
    Representa uma transação financeira.
    
    Attributes:
        descricao: Descrição da transação
        valor: Valor da transação (sempre positivo)
        tipo: Tipo de transação (entrada ou saída)
        data: Data da transação
        categoria: Categoria da transação
    """
    descricao: str
    valor: Decimal
    tipo: TipoTransacao
    data: datetime
    categoria: str = "Geral"
    
    def __post_init__(self):
        """Validações após inicialização."""
        if self.valor <= 0:
            raise ValueError("Valor deve ser positivo")
        if not self.descricao.strip():
            raise ValueError("Descrição não pode estar vazia")
    
    def __repr__(self) -> str:
        sinal = "+" if self.tipo == TipoTransacao.ENTRADA else "-"
        return f"{sinal}R$ {self.valor:.2f} - {self.descricao} ({self.categoria})"


@dataclass
class Mes:
    """
    Representa um mês de transações.
    
    Attributes:
        ano: Ano
        mes: Mês (1-12)
        transacoes: Lista de transações do mês
    """
    ano: int
    mes: int
    transacoes: List[Transacao] = field(default_factory=list)
    
    def __post_init__(self):
        """Validações após inicialização."""
        if not (1 <= self.mes <= 12):
            raise ValueError("Mês deve estar entre 1 e 12")
        if self.ano < 2000:
            raise ValueError("Ano inválido")
    
    def adicionar_transacao(self, transacao: Transacao) -> None:
        """Adiciona uma transação ao mês."""
        # Validar se a data pertence a este mês
        if transacao.data.year != self.ano or transacao.data.month != self.mes:
            raise ValueError(
                f"Transação deve ser de {self.mes:02d}/{self.ano}"
            )
        self.transacoes.append(transacao)
    
    def remover_transacao(self, indice: int) -> Optional[Transacao]:
        """Remove uma transação pelo índice."""
        if 0 <= indice < len(self.transacoes):
            return self.transacoes.pop(indice)
        return None
    
    def __str__(self) -> str:
        nomes_meses = [
            "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
            "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
        ]
        return f"{nomes_meses[self.mes - 1]}/{self.ano}"


@dataclass
class Resumo:
    """
    Resumo financeiro de um mês.
    
    Attributes:
        total_entradas: Soma de todas as entradas
        total_saidas: Soma de todas as saídas
        saldo: Saldo final (entradas - saídas)
        quantidade_transacoes: Total de transações
        entradas_por_categoria: Entradas agrupadas por categoria
        saidas_por_categoria: Saídas agrupadas por categoria
    """
    total_entradas: Decimal
    total_saidas: Decimal
    saldo: Decimal
    quantidade_transacoes: int
    entradas_por_categoria: dict = field(default_factory=dict)
    saidas_por_categoria: dict = field(default_factory=dict)
    
    def percentual_saida(self) -> Decimal:
        """Calcula percentual de saída em relação às entradas."""
        if self.total_entradas == 0:
            return Decimal(0)
        return (self.total_saidas / self.total_entradas) * 100
    
    def __str__(self) -> str:
        return f"Resumo(Entradas: R${self.total_entradas:.2f}, Saídas: R${self.total_saidas:.2f}, Saldo: R${self.saldo:.2f})"
