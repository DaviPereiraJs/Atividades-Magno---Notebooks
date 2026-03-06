import pandas as pd
from IPython.display import display

# Dados base
li = pd.DataFrame({"v": [1,2,3]}, index=list("abc"))
ri = pd.DataFrame({"w": [10,20]}, index=list("ab"))

mi = pd.MultiIndex.from_arrays([list("AABBB"), [1,1,2,2,3]], names=["g","k"])
rmi = pd.DataFrame({"z": [5,6,7,8,9]}, index=mi)
lcols = pd.DataFrame({"g": list("AABAB"), "k": [1,2,1,3,2], "t": range(5)})

# --- 1. Juntar li e ri por índice (outer) com merge e com join ---
print("Resultado usando merge (outer):")
merge_outer = pd.merge(li, ri, left_index=True, right_index=True, how="outer")
display(merge_outer)

print("Resultado usando join (outer):")
# O join por padrão usa os índices, então o código fica mais limpo
join_outer = li.join(ri, how="outer")
display(join_outer)

# --- 2. Merge de lcols com rmi (MultiIndex no lado direito) ---
print("Merge INNER (Colunas à esquerda x Índice à direita):")
merge_mi_inner = pd.merge(lcols, rmi, left_on=["g", "k"], right_index=True)
display(merge_mi_inner)

print("Merge OUTER (Colunas à esquerda x Índice à direita):")
merge_mi_outer = pd.merge(lcols, rmi, left_on=["g", "k"], right_index=True, how="outer")
display(merge_mi_outer)