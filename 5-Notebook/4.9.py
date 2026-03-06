import pandas as pd
import numpy as np
from IPython.display import display

# Dados base
a = pd.Series([np.nan, 2.5, 0.0, np.nan], index=list("abcd"))
b = pd.Series([0.0, np.nan, 2.0, 5.0], index=list("acde"))

df1 = pd.DataFrame({"A":[1.0, np.nan, 5.0, np.nan], "B":[np.nan, 2.0, np.nan, 6.0]}, index=list("abcd"))
df2 = pd.DataFrame({"A":[5.0, 4.0, np.nan], "B":[np.nan, 3.0, 4.0]}, index=list("bcd"))

# --- 1 e 2. combine_first simples ---
print("combine_first em Series:")
display(a.combine_first(b))

print("combine_first em DataFrames:")
display(df1.combine_first(df2))

# --- 3. Limitando colunas previamente ---
print("combine_first limitando colunas (ex: apenas coluna A):")
# Se limitarmos antes, ele só tenta preencher os NaNs da coluna 'A'
display(df1[["A"]].combine_first(df2))