import pandas as pd
from IPython.display import display

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS
# ==========================================
# df_esq tem a chave 'b' duplicada e a chave 'c' exclusiva
df_esq = pd.DataFrame({'key': ['a', 'b', 'b', 'c'], 'valor_esq': [1, 2, 3, 4]})

# df_dir tem a chave 'b' única e a chave 'd' exclusiva
df_dir = pd.DataFrame({'key': ['a', 'b', 'd'], 'valor_dir': [10, 20, 30]})

print("DataFrame Esquerda (df_esq):")
display(df_esq)
print("\nDataFrame Direita (df_dir):")
display(df_dir)

# ==========================================
# 2. RESOLUÇÃO DAS TAREFAS
# ==========================================

print("\n--- 1. Merge INNER ---")
# Traz apenas as chaves que existem em AMBOS os DataFrames
inner_join = pd.merge(df_esq, df_dir, on="key", how="inner")
display(inner_join)

print("Contagem de linhas por chave (INNER):")
display(inner_join['key'].value_counts())

print("\n--- 2. Merge LEFT ---")
# Garante todas as linhas da esquerda. O que não achar na direita, preenche com NaN.
left_join = pd.merge(df_esq, df_dir, on="key", how="left")
display(left_join)

print("\n--- 3. Merge OUTER ---")
# Junta tudo de todos. Quem não tiver correspondência de um lado ou de outro, recebe NaN.
outer_join = pd.merge(df_esq, df_dir, on="key", how="outer")
display(outer_join)