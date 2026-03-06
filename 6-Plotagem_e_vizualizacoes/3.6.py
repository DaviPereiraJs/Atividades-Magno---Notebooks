import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
n_linhas = 150

# Simulando uma correlação onde mais comentários = mais tempo de resolução
no_comments = np.random.poisson(lam=5, size=n_linhas)
bft = no_comments * 3.5 + np.random.normal(loc=10, scale=8, size=n_linhas)

df = pd.DataFrame({
    'Key': [f"BUG-{i}" for i in range(1, n_linhas + 1)],
    'NoComments': no_comments,
    'BFT': bft
})

# Inserindo alguns valores <= 0 para testar o filtro
df.loc[0:5, 'BFT'] = 0 

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Calcular o p95 da coluna BFT original
p95 = df['BFT'].quantile(0.95)

# Passo B: Filtrar os dados (BFT > 0 E BFT <= p95)
# O uso dos parênteses ao redor de cada condição e o operador '&' são obrigatórios no Pandas
df_filtrado = df[(df['BFT'] > 0) & (df['BFT'] <= p95)].copy()

# Passo C: Criar a figura
plt.figure(figsize=(10, 6))

# Passo D: Plotar o gráfico de dispersão com regressão (regplot)
sns.regplot(
    data=df_filtrado, 
    x='NoComments', 
    y='BFT',
    scatter_kws={'alpha': 0.6, 'color': 'steelblue'}, # Estilo das bolinhas
    line_kws={'color': 'red', 'linewidth': 2}         # Estilo da linha de regressão
)

# Passo E: Identificar e anotar os 3 maiores "outliers" (maiores BFTs dentro do filtro)
# Usamos nlargest(3) para pegar as 3 linhas com os maiores valores de BFT
top_3 = df_filtrado.nlargest(3, 'BFT')

for index, row in top_3.iterrows():
    plt.annotate(
        text=row['Key'],                             # O texto que vai aparecer (ex: BUG-42)
        xy=(row['NoComments'], row['BFT']),          # A coordenada (X, Y) do ponto
        xytext=(0, 10),                              # Desloca o texto 10 pixels para cima
        textcoords="offset points",                  # Avisa que xytext é um deslocamento em pixels
        ha='center',                                 # Centraliza o texto horizontalmente
        fontsize=9,
        fontweight='bold',
        color='darkred'
    )

# Adicionando títulos e rótulos
plt.title(f'Dispersão e Regressão: NoComments x BFT\n(Filtrado: BFT > 0 e <= p95 [{p95:.2f}])', fontsize=14)
plt.xlabel('Número de Comentários (NoComments)', fontsize=12)
plt.ylabel('Bug Fixing Time (BFT)', fontsize=12)

# Grade para facilitar a leitura
plt.grid(True, linestyle='--', alpha=0.5)

# Ajustar o layout
plt.tight_layout()

# Exibir o gráfico
plt.show()