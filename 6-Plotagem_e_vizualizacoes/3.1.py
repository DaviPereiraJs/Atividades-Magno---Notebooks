import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
datas_aleatorias = pd.date_range(start='2023-01-01', end='2023-12-31', periods=150)
df = pd.DataFrame({'CreationDate': datas_aleatorias, 'IssueID': range(150)})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Garantir que a coluna 'CreationDate' seja do tipo datetime
df['CreationDate'] = pd.to_datetime(df['CreationDate'])

# Passo B: Definir a data como índice do DataFrame (Obrigatório para usar .resample)
df_idx = df.set_index('CreationDate')

# Passo C: Reamostrar por mês ('ME' = Month End) e contar o número de issues criadas
# Usamos .size() para contar quantas linhas caem em cada mês
issues_por_mes = df_idx.resample('ME').size()

# Passo D: Plotar a série com os parâmetros solicitados
plt.figure(figsize=(10, 6))

issues_por_mes.plot(
    drawstyle="steps-post", # Estilo em degraus
    marker="o",             # Adiciona os marcadores (bolinhas) nos pontos
    rot=45,                 # Rotaciona os ticks do eixo X em 45 graus
    color='b',
    title="Criação de Issues por Mês"
)

# Adicionando rótulos para deixar o gráfico mais bonito
plt.xlabel("Mês")
plt.ylabel("Quantidade de Issues Criadas")
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() # Ajusta as margens para não cortar as datas rotacionadas

# Exibe o gráfico
plt.show()