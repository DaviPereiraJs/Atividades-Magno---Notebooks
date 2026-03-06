import pandas as pd
import numpy as np
from IPython.display import display

# Criando um DataFrame base formato 'Largo' (Wide) para iniciar
datas = pd.date_range("2023-01-01", periods=3)
wide = pd.DataFrame({"item1": [10, 20, 30], "item2": [40, 50, 60]}, index=datas)
wide.index.name = "date"
wide.columns.name = "item"

print("1. DataFrame Formato Largo (Original):")
display(wide)

# --- Tarefa 1: wide para long com stack ---
print("\n2. Formato Longo (usando stack):")
long = wide.stack().reset_index().rename(columns={0:"value"})
display(long)

# --- Tarefa 2: long para wide com pivot ---
print("\n3. De volta para o formato Largo (usando pivot):")
wide_back = long.pivot(index="date", columns="item", values="value")
display(wide_back)

# --- Tarefa 3: Adicionando coluna e criando colunas hierárquicas ---
print("\n4. Pivot com múltiplas colunas de valores (Cria MultiIndex nas colunas):")
long["value2"] = np.random.randint(100, 200, size=len(long)) # Coluna aleatória
# Ao não informar o parâmetro 'values', o pivot usa todas as colunas de valor disponíveis
wide_hierarquico = long.pivot(index="date", columns="item")
display(wide_hierarquico)

# --- Tarefa 4: Uso do pd.melt ---
print("\n5. Convertendo com pd.melt e voltando com pivot:")
df_base = pd.DataFrame({"key": ["k1", "k2"], "A": [1, 2], "B": [3, 4], "C": [5, 6]})

# df para formato longo (derretido)
df_melted = pd.melt(df_base, id_vars=["key"], value_vars=["A", "B", "C"], var_name="variavel", value_name="valor")
display(df_melted)

# Retornando ao formato largo original
df_unmelted = df_melted.pivot(index="key", columns="variavel", values="valor").reset_index()
df_unmelted.columns.name = None # Limpa o nome do eixo das colunas para ficar igual ao original
display(df_unmelted)