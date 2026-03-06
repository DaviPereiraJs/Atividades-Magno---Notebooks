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

# Lista de colunas exigidas pelo exercício
colunas = ["NoComments", "NoAttachments", "NoCommits", "NoAuthors", "NoCommitters", "BFT"]

# Simulando dados numéricos para essas colunas
df = pd.DataFrame({
    "NoComments": np.random.poisson(lam=3, size=n_linhas),
    "NoAttachments": np.random.poisson(lam=1, size=n_linhas),
    "NoCommits": np.random.poisson(lam=5, size=n_linhas),
    "NoAuthors": np.random.poisson(lam=2, size=n_linhas),
    "NoCommitters": np.random.poisson(lam=2, size=n_linhas),
    "BFT": np.random.exponential(scale=10, size=n_linhas)
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Selecionar apenas as colunas desejadas para evitar que o pairplot tente 
# plotar dezenas de colunas que talvez existam no seu DataFrame original.
df_selecionado = df[colunas]

# Passo B: Criar o pairplot
# Observação: Dependendo da quantidade de dados, o pairplot pode demorar alguns segundos para renderizar.
grafico = sns.pairplot(
    data=df_selecionado,
    diag_kind="kde",                   # Gráfico de densidade na diagonal principal
    plot_kws={'alpha': 0.6,            # Transparência das bolinhas nos gráficos de dispersão
              'color': 'steelblue'}    # Cor das bolinhas (opcional)
)

# Passo C: Adicionar um título geral ao gráfico
# O y=1.02 eleva um pouco o título para não sobrepor o topo do pairplot
grafico.figure.suptitle("Pairplot: Correlações entre Contagens e BFT", y=1.02, fontsize=16, fontweight='bold')

# Exibir o gráfico
plt.show()