import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
n_linhas = 400

tipos = ['Bug', 'Melhoria', 'Tarefa']
prioridades = ['Baixa', 'Média', 'Alta', 'Crítica']

df = pd.DataFrame({
    'Type': np.random.choice(tipos, size=n_linhas),
    'Priority': np.random.choice(prioridades, size=n_linhas),
    # Simulando tempos de resolução com alguns valores negativos e outliers
    'BFT': np.random.normal(loc=20, scale=15, size=n_linhas)
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Calcular o limite superior p95 para a coluna BFT
p95 = df['BFT'].quantile(0.95)

# Passo B: Filtrar os dados para manter apenas BFT positivo (> 0) e cortar os outliers (<= p95)
df_filtrado = df[(df['BFT'] > 0) & (df['BFT'] <= p95)].copy()

# Passo C: Criar o gráfico com catplot
# kind="bar" vai automaticamente calcular a MÉDIA do eixo Y (BFT) para cada grupo do eixo X (Type)
grafico = sns.catplot(
    data=df_filtrado,
    kind="bar",
    x='Type',
    y='BFT',
    hue='Priority',             # Divide as barras por Prioridade com cores diferentes
    palette='Set2',             # Paleta de cores agradável do Seaborn
    height=6,                   # Altura do gráfico
    aspect=1.5,                 # Largura do gráfico (1.5x a altura)
    errorbar=None               # Remove as linhas pretas de margem de erro no topo das barras (opcional, deixa mais limpo)
)

# Passo D: Ajustando rótulos e títulos
# No catplot, o ideal é usar os métodos do próprio objeto retornado (grafico) para mexer nos eixos
grafico.set_axis_labels("Tipo de Issue (Type)", "Média do Tempo de Resolução (BFT)")

# Adicionando um título geral ao gráfico
grafico.figure.suptitle(f"Média de Resolução por Tipo e Prioridade\n(Filtrado: BFT > 0 e <= p95 [{p95:.2f}])", y=1.05, fontsize=14)

# Exibir o gráfico
plt.show()