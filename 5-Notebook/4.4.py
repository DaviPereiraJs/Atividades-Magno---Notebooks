import pandas as pd

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS
# ==========================================
# Criando um DataFrame simples com 4 colunas
df = pd.DataFrame({
    'a': [1, 2, 3, 4],
    'b': ['X', 'X', 'Y', 'Y'],
    'c': ['Alfa', 'Beta', 'Alfa', 'Beta'],
    'd': [100, 200, 300, 400]
})

print("DataFrame Original:")
display(df)

# ==========================================
# 2. RESOLUÇÃO DAS TAREFAS
# ==========================================

print("\n--- 1. set_index(['b', 'c']) com drop=False ---")
# Transforma 'b' e 'c' no índice (MultiIndex), mas NÃO as remove das colunas
df_multi = df.set_index(['b', 'c'], drop=False)
display(df_multi)

print("\n--- 2. reset_index na saída anterior ---")
# IMPORTANTE: Como usamos drop=False antes, as colunas 'b' e 'c' já existem no DataFrame.
# Se fizermos apenas .reset_index(), o Pandas vai tentar pegar o índice e transformar 
# em colunas novamente, o que geraria um erro ("cannot insert b, already exists").
# Por isso, usamos drop=True aqui, para descartar o índice atual e manter as colunas que já estavam lá.
df_reset = df_multi.reset_index(drop=True)
display(df_reset)