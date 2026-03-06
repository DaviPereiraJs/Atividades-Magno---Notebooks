import pandas as pd
import numpy as np
from IPython.display import display

# Dados base
s1 = pd.Series([0,1], index=["a","b"])
s2 = pd.Series([2,3,4], index=["c","d","e"])
s3 = pd.Series([5,6], index=["e","f"]) 

df1 = pd.DataFrame(np.arange(6).reshape(3,2), index=list("abc"), columns=["x","y"])
df2 = pd.DataFrame(np.arange(4).reshape(2,2)+10, index=list("ac"), columns=["y","z"])

# --- 1. Concatenação de Series ---
print("Concat ao longo das linhas (axis=0):")
s_linhas = pd.concat([s1, s2, s3], axis=0)
display(s_linhas)

print("Concat ao longo das colunas com join='inner':")
# Vai retornar vazio! Como join='inner' busca a interseção dos índices e 
# não há nenhum índice que exista em s1, s2 E s3 simultaneamente, o resultado é nulo.
s_colunas_inner = pd.concat([s1, s2, s3], axis="columns", join="inner")
display(s_colunas_inner)

# --- 2. Concatenação de DataFrames (Colunas com MultiIndex) ---
print("Concat nas colunas usando keys e names:")
df_cols_keys = pd.concat([df1, df2], axis="columns", keys=["L", "R"], names=["blk", "col"])
display(df_cols_keys)

# --- 3. Concatenação de DataFrames (Linhas ignorando índice) ---
print("Concat nas linhas com ignore_index=True:")
# Recria um índice numérico limpo de 0 a 4, ignorando o "a,b,c" original
df_linhas_ignore = pd.concat([df1, df2], axis=0, ignore_index=True)
display(df_linhas_ignore)   