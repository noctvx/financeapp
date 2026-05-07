# Guia de Desenvolvimento - Controle Financeiro

## 🏗️ Arquitetura e Design

### Princípios Aplicados

1. **Separação de Responsabilidades (SoC)**
   - `models.py`: Definição de entidades e validações
   - `services.py`: Lógica de negócio
   - `formatter.py`: Apresentação visual
   - `main.py`: Orquestração e interface

2. **Domain-Driven Design (DDD)**
   - Entidades de domínio bem definidas
   - Value Objects com validações
   - Serviços de aplicação

3. **SOLID Principles**
   - Single Responsibility: Cada classe tem uma razão para mudar
   - Open/Closed: Fácil estender sem modificar
   - Liskov Substitution: Tipos são consistentes
   - Interface Segregation: Interfaces pequenas e específicas
   - Dependency Inversion: Não depende de detalhes

## 📊 Fluxo de Dados

```
main.py (Interface)
    ↓
FinanceService (Lógica)
    ↓
Models (Domínio)
    ↓
Formatter (Apresentação)
```

## 💡 Decisões de Design

### 1. Por que usar `Decimal` para valores monetários?

```python
from decimal import Decimal

# ✗ Evitar: Problemas de precisão com floats
valor = 0.1 + 0.2  # 0.30000000000000004

# ✓ Correto: Precisão exata com Decimal
valor = Decimal("0.1") + Decimal("0.2")  # 0.3
```

### 2. Por que `dataclasses`?

```python
# Menos boilerplate que POO tradicional
# __init__, __repr__ automáticos
# Type hints nativos
# Validações em __post_init__
```

### 3. Por que separar Transacao de Mes?

- Transacao: Representa um evento único
- Mes: Agrupa transações de um período
- Resumo: Agrega dados em indicadores

Cada nível de agregação tem responsabilidades específicas.

### 4. Por que FinanceService?

- Centraliza lógica de cálculos
- Facilita manutenção e testes
- Permite múltiplas implementações no futuro
- Desacopla modelo de operações

## 🧪 Estratégia de Testes

### Pirâmide de Testes

```
         △ UI (Manual)
        △△ Integração
       △△△ Testes Unitários
```

Implementamos principalmente testes unitários focando em:
- Validações de domínio
- Cálculos financeiros
- Operações CRUD
- Casos extremos

### Rodando Testes

```bash
# Todos os testes
python tests.py -v

# Teste específico
python tests.py TestFinanceService.test_calcular_resumo -v
```

## 📈 Métricas de Qualidade

### Cobertura Esperada
- models.py: ~95%
- services.py: ~85%
- formatter.py: ~70% (principalmente visual)
- main.py: ~60% (principalmente interativo)

### Type Coverage
- 100% de type hints em modelos
- 100% de type hints em serviços
- Completo em estruturas críticas

## 🔧 Como Estender

### Adicionar Nova Categoria

```python
# Em main.py, na função adicionar_saida()
categorias_padrao = [
    "Aluguel",
    "Alimentação",
    "Nova Categoria",  # ← Adicione aqui
]
```

### Adicionar Nova Métrica

```python
# Em services.py, na classe FinanceService
def calcular_nova_metrica(self, ano: int, mes: int) -> Decimal:
    """Calcula uma nova métrica."""
    resumo = self.obter_resumo(ano, mes)
    # Seu cálculo aqui
    return resultado
```

### Adicionar Novo Tipo de Análise

```python
# Em formatter.py
@classmethod
def nova_visualizacao(cls, dados) -> str:
    """Cria nova visualização."""
    resultado = cls.titulo("NOVA ANÁLISE")
    # Sua formatação aqui
    return resultado
```

## 🎯 Casos de Uso Principais

### UC-1: Registrar Receita
```
1. Usuário acessa menu principal
2. Seleciona "Adicionar entrada"
3. Digite: descrição, valor, categoria
4. Sistema valida e salva
5. Exibe confirmação
```

### UC-2: Visualizar Resumo
```
1. Usuário acessa menu principal
2. Seleciona "Ver resumo mensal"
3. Sistema calcula indicadores
4. Exibe dashboard visual
```

### UC-3: Analisar Gastos por Categoria
```
1. Usuário acessa "Análise por categoria"
2. Sistema agrupa transações
3. Exibe tabelas e gráficos
4. Usuário visualiza distribuição
```

## 🐛 Tratamento de Erros

A aplicação implementa:

```python
# Validações em camada de modelo
class Transacao:
    def __post_init__(self):
        if self.valor <= 0:
            raise ValueError("Valor deve ser positivo")

# Tratamento em camada de serviço
def adicionar_entrada(self, ...):
    try:
        transacao = Transacao(...)
        mes.adicionar_transacao(transacao)
    except ValueError as e:
        raise AppError(f"Erro ao adicionar: {e}")

# Captura em UI
def adicionar_entrada(self):
    try:
        # ...
    except Exception as e:
        print(f"{Formatador.VERMELHO}Erro: {str(e)}")
```

## 📚 Documentação de Código

Cada componente possui:

```python
"""
Breve descrição
Descrição mais longa se necessário.
"""

class NomeDaClasse:
    """
    Documentação da classe.
    
    Attributes:
        attr1: Descrição
        attr2: Descrição
    """
    
    def metodo(self, param: type) -> return_type:
        """
        Documentação do método.
        
        Args:
            param: Descrição
            
        Returns:
            Descrição do retorno
            
        Raises:
            ValueError: Quando alguma validação falha
        """
```

## 🚀 Performance

### Complexidade de Operações

- Adicionar transação: O(1)
- Obter resumo: O(n) onde n = transações do mês
- Agrupar por categoria: O(n)
- Ordenar transações: O(n log n)

Para volumes normais (< 1000 transações/mês), performance é excelente.

### Otimizações Possíveis

1. Cache de resumos (não mudam até nova transação)
2. Índices por categoria
3. Agregação em background para múltiplos meses

## 🔒 Segurança

Considerações implementadas:

1. **Validações**: Rigorosas em todas as entradas
2. **Type Safety**: Type hints completos
3. **Imutabilidade**: Valores monetários com Decimal
4. **Isolamento**: Cada mês é independente

Não implementado (fora do escopo):
- Autenticação
- Criptografia
- Auditoria de mudanças

## 📝 Convenções

### Naming
- Classes: PascalCase
- Funções/métodos: snake_case
- Constantes: UPPER_SNAKE_CASE
- Variáveis privadas: _leading_underscore

### Comentários
- Use docstrings para documentação
- Use comentários apenas para lógica complexa
- Evite comentários óbvios

### Imports
- Biblioteca padrão primeiro
- Depois imports locais
- Agrupados logicamente

## 🎓 Aprendizados

Este projeto demonstra:

✓ Arquitetura limpa e bem organizada
✓ Type hints para melhor documentação
✓ Validações rigorosas de dados
✓ Cálculos precisos com Decimal
✓ Testes abrangentes
✓ Separação clara de responsabilidades
✓ Formatação visual atraente
✓ Documentação completa

---

**Para contribuições**, siga as convenções acima e adicione testes para novas funcionalidades.
