import pandas as pd
import numpy as np
from IPython.display import display

# ==========================================
# 1. Criação da Series com MultiIndex
# ==========================================
# Definindo os níveis: 'outer' (letras) e 'inner' (números)
indices = pd.MultiIndex.from_tuples(
    [('a', 1), ('a', 2), ('b', 1), ('b', 2), ('c', 1), ('c', 2)],
    names=['outer', 'inner']
)
# Criando a Series com valores aleatórios para preencher
s = pd.Series(np.random.randint(10, 100, size=6), index=indices)

print("Series Original com MultiIndex:")
display(s)

# ==========================================
# 2. Seleções Parciais
# ==========================================
print("\n--- Selecionando entradas do rótulo externo 'b' ---")
selecao_b = s.loc['b']
display(selecao_b)

print("\n--- Selecionando entradas do nível interno '2' ---")
selecao_inner_2 = s.loc[:, 2]
display(selecao_inner_2)

# ==========================================
# 3. Aplicando unstack e stack
# ==========================================
print("\n--- Aplicando unstack() (inner vira coluna) ---")
s_unstacked = s.unstack()
display(s_unstacked)

print("\n--- Recuperando a Series original com stack() ---")
s_restacked = s_unstacked.stack()
display(s_restacked)

# ==========================================
# 4. Aplicando unstack no nível externo
# ==========================================
print("\n--- Aplicando unstack(level='outer') ---")
s_unstacked_outer = s.unstack(level="outer")
display(s_unstacked_outer)