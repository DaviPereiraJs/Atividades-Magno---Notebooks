import pandas as pd
import numpy as np
from IPython.display import display

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS COM MULTIINDEX 
# NAS LINHAS E COLUNAS
# ==========================================
np.random.seed(42)

# MultiIndex para as LINHAS (níveis: 'k' e 'j')
linhas = pd.MultiIndex.from_product(
    [['A', 'B'], [1, 2]], 
    names=['k', 'j']
)

# MultiIndex para as COLUNAS (níveis: 'axis' e 'var')
colunas = pd.MultiIndex.from_product(
    [['X', 'Y'], ['val1', 'val2']], 
    names=['axis', 'var']
)

# Criando o DataFrame (4x4)
df = pd.DataFrame(np.random.randint(1, 10, size=(4, 4)), index=linhas, columns=colunas)

print("DataFrame Original:")
display(df)

# ==========================================
# 2. RESOLUÇÃO DAS TAREFAS
# ==========================================

print("\n--- 1. Agregando a SOMA por nível 'k' (linhas) ---")
# Agrupa as linhas que têm o mesmo valor no nível 'k' (A ou B) e soma os valores
soma_k = df.groupby(level='k').sum()
display(soma_k)

print("\n--- 2. Agregando a MÉDIA por nível 'axis' nas colunas ---")
# Usando a dica do exercício: transpor (.T), agrupar nas linhas (agora colunas originais), 
# calcular a média e transpor de volta (.T)
media_axis = df.T.groupby(level='axis').agg('mean').T
display(media_axis)

# Nota: Em versões mais recentes do Pandas, você também poderia fazer direto sem transpor:
# media_axis_direto = df.groupby(level='axis', axis=1).mean()