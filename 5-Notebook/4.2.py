import pandas as pd
import numpy as np
from IPython.display import display

# ==========================================
# 1. Recriando a Series do exercício anterior
# ==========================================
np.random.seed(42)
indices = pd.MultiIndex.from_tuples(
    [('a', 1), ('a', 2), ('b', 1), ('b', 2), ('c', 1), ('c', 2)],
    names=['outer', 'inner']
)
s = pd.Series(np.random.randint(10, 100, size=6), index=indices)

print("Series Original:")
display(s)

# ==========================================
# 2. Tarefa 1: swaplevel
# ==========================================
print("\n--- 1. Trocando os níveis com swaplevel('outer', 'inner') ---")
# O nível 'inner' vai para fora e o 'outer' vai para dentro
s_swapped = s.swaplevel("outer", "inner")
display(s_swapped)

# ==========================================
# 3. Tarefa 2: sort_index pelo nível interno
# ==========================================
print("\n--- 2. Ordenando pelo nível interno original (level='inner') ---")
# Mantém a estrutura original, mas agrupa os 1s primeiro, depois os 2s
s_sorted_inner = s.sort_index(level="inner")
display(s_sorted_inner)

# ==========================================
# 4. Tarefa 3: Combinar swaplevel e sort_index
# ==========================================
print("\n--- 3. Combinando: trocando níveis e ordenando pelo novo nível externo ---")
# Aqui, encadeamos os métodos. Após o swaplevel, o nível chamado "inner" 
# passa a ser o nível externo (nível 0). Então, ordenamos por ele.
s_combinado = s.swaplevel("outer", "inner").sort_index(level=0)
display(s_combinado)