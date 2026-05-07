"""
Formatação e visualização dos dados financeiros.
Interface visual inspirada em aplicações modernas.
"""

from decimal import Decimal
from typing import List, Dict
from models import Transacao, TipoTransacao, Resumo


class Formatador:
    """Responsável pela formatação visual dos dados."""
    
    # Cores ANSI (para terminal)
    VERDE = "\033[92m"
    VERMELHO = "\033[91m"
    AMARELO = "\033[93m"
    AZUL = "\033[94m"
    CINZA = "\033[90m"
    BRANCO = "\033[97m"
    RESET = "\033[0m"
    NEGRITO = "\033[1m"
    
    @staticmethod
    def valor_formatado(valor: Decimal, com_sinal: bool = False) -> str:
        """Formata um valor monetário."""
        if com_sinal:
            sinal = "+" if valor >= 0 else ""
            return f"{sinal}R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    
    @staticmethod
    def linha_separadora(tamanho: int = 80) -> str:
        """Cria uma linha separadora."""
        return "─" * tamanho
    
    @staticmethod
    def titulo(texto: str, tamanho: int = 80) -> str:
        """Formata um título."""
        padding = (tamanho - len(texto)) // 2
        return f"\n{'═' * tamanho}\n{' ' * padding}{texto}\n{'═' * tamanho}\n"
    
    @classmethod
    def transacao_formatada(cls, transacao: Transacao, indice: int = None) -> str:
        """Formata uma transação para exibição."""
        if transacao.tipo == TipoTransacao.ENTRADA:
            cor = cls.VERDE
            sinal = "+"
        else:
            cor = cls.VERMELHO
            sinal = "-"
        
        valor_str = cls.valor_formatado(transacao.valor)
        
        if indice is not None:
            return (f"  [{indice}] {cor}{sinal}{cls.RESET} {valor_str:<15} "
                   f"│ {transacao.descricao:<25} │ {transacao.categoria:<12} "
                   f"│ {transacao.data.strftime('%d/%m'):<6}")
        else:
            return (f"  {cor}{sinal}{cls.RESET} {valor_str:<15} "
                   f"│ {transacao.descricao:<25} │ {transacao.categoria:<12}")
    
    @classmethod
    def resumo_visual(cls, mes_str: str, resumo: Resumo) -> str:
        """Cria uma visualização completa do resumo mensal."""
        resultado = cls.titulo(f"RESUMO FINANCEIRO - {mes_str}")
        
        # Indicadores principais
        resultado += f"\n{cls.NEGRITO}INDICADORES PRINCIPAIS{cls.RESET}\n"
        resultado += cls.linha_separadora() + "\n"
        
        # Total de entradas (verde)
        entrada_formatada = cls.valor_formatado(resumo.total_entradas)
        resultado += (f"  {cls.VERDE}Entradas{cls.RESET:<20} "
                     f"{entrada_formatada:>15}\n")
        
        # Total de saídas (vermelho)
        saida_formatada = cls.valor_formatado(resumo.total_saidas)
        resultado += (f"  {cls.VERMELHO}Saídas{cls.RESET:<20} "
                     f"{saida_formatada:>15}\n")
        
        # Saldo (verde ou vermelho)
        cor_saldo = cls.VERDE if resumo.saldo >= 0 else cls.VERMELHO
        saldo_formatado = cls.valor_formatado(resumo.saldo)
        resultado += (f"  {cor_saldo}{cls.NEGRITO}SALDO{cls.RESET:<20} "
                     f"{saldo_formatado:>15}\n")
        
        # Percentual de saída
        percentual = resumo.percentual_saida()
        resultado += (f"  {cls.AMARELO}Saída/Entrada{cls.RESET:<20} "
                     f"{percentual:>14.1f}%\n")
        
        # Total de transações
        resultado += (f"  {cls.AZUL}Transações{cls.RESET:<20} "
                     f"{resumo.quantidade_transacoes:>15}\n")
        
        return resultado
    
    @classmethod
    def tabela_transacoes(
        cls, 
        transacoes: List[Transacao],
        titulo: str = "TRANSAÇÕES"
    ) -> str:
        """Cria uma tabela formatada de transações."""
        if not transacoes:
            return f"\n{cls.CINZA}Nenhuma transação encontrada.{cls.RESET}\n"
        
        resultado = f"\n{cls.NEGRITO}{titulo}{cls.RESET}\n"
        resultado += cls.linha_separadora() + "\n"
        resultado += "  ID │ R$              │ Descrição             │ Categoria    │ Data\n"
        resultado += cls.linha_separadora() + "\n"
        
        for i, transacao in enumerate(transacoes):
            resultado += cls.transacao_formatada(transacao, i) + "\n"
        
        resultado += cls.linha_separadora() + "\n"
        return resultado
    
    @classmethod
    def tabela_categorias(
        cls,
        categorias: Dict[str, Decimal],
        tipo: TipoTransacao,
        titulo: str = "POR CATEGORIA"
    ) -> str:
        """Cria uma tabela de totais por categoria."""
        if not categorias:
            return ""
        
        cor = cls.VERDE if tipo == TipoTransacao.ENTRADA else cls.VERMELHO
        resultado = f"\n{cls.NEGRITO}{titulo}{cls.RESET}\n"
        resultado += cls.linha_separadora() + "\n"
        
        # Ordena por valor decrescente
        categorias_ordenadas = sorted(categorias.items(), key=lambda x: x[1], reverse=True)
        
        for categoria, valor in categorias_ordenadas:
            valor_fmt = cls.valor_formatado(valor)
            resultado += f"  {cor}▪{cls.RESET} {categoria:<20} {valor_fmt:>15}\n"
        
        resultado += cls.linha_separadora() + "\n"
        return resultado
    
    @classmethod
    def grafico_barras_simples(
        cls,
        dados: Dict[str, Decimal],
        tamanho_maximo: int = 50
    ) -> str:
        """Cria um gráfico de barras simples."""
        if not dados:
            return ""
        
        resultado = ""
        valor_maximo = max(dados.values())
        
        if valor_maximo == 0:
            return resultado
        
        for label, valor in sorted(dados.items(), key=lambda x: x[1], reverse=True):
            proporcao = int((valor / valor_maximo) * tamanho_maximo)
            barra = "█" * proporcao
            valor_fmt = cls.valor_formatado(valor)
            resultado += f"  {label:<15} {barra:<{tamanho_maximo}} {valor_fmt}\n"
        
        return resultado
    
    @classmethod
    def cartao(
        cls,
        titulo: str,
        conteudo: str,
        cor: str = None
    ) -> str:
        """Cria um cartão visual para exibir informações."""
        largura = 70
        cor = cor or cls.AZUL
        
        resultado = f"\n{cor}╔{'═' * (largura - 2)}╗{cls.RESET}\n"
        resultado += f"{cor}║{cls.RESET} {cls.NEGRITO}{titulo:<{largura - 4}}{cls.RESET} {cor}║{cls.RESET}\n"
        resultado += f"{cor}╠{'═' * (largura - 2)}╣{cls.RESET}\n"
        
        for linha in conteudo.split('\n'):
            if linha.strip():
                resultado += f"{cor}║{cls.RESET} {linha:<{largura - 4}} {cor}║{cls.RESET}\n"
        
        resultado += f"{cor}╚{'═' * (largura - 2)}╝{cls.RESET}\n"
        
        return resultado
