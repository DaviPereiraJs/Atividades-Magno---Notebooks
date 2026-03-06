import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
# Simulando tempos de resolução (a maioria rápido, alguns demorados)
tempos_normais = np.random.exponential(scale=10, size=500)
# Criando outliers (tempos absurdamente altos)
outliers = np.random.uniform(100, 300, size=20) 

df = pd.DataFrame({
    'BFT': np.concatenate([tempos_normais, outliers])
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Encontrar o limite superior (p95 - percentil 95)
# Isso significa "pegar o valor que é maior que 95% de todos os dados"
p95 = df['BFT'].quantile(0.95)

# Passo B: Filtrar o DataFrame para remover os outliers
# Mantemos apenas as linhas onde o BFT é menor ou igual ao p95
df_filtrado = df[df['BFT'] <= p95]

# Passo C: Criar a figura
plt.figure(figsize=(10, 6))

# Passo D: Plotar o histograma com KDE usando o Seaborn
sns.histplot(
    data=df_filtrado, 
    x='BFT', 
    kde=True,         # Adiciona a linha de densidade (Kernel Density Estimate)
    stat='density',   # Transforma o eixo Y de "contagem" para "densidade"
    color='purple',
    bins=25           # Número de barras (ajuste conforme a necessidade dos seus dados)
)

# Adicionando títulos e rótulos
plt.title(f'Distribuição do Tempo de Resolução (BFT)\n(Outliers removidos: limite p95 = {p95:.2f})', fontsize=14)
plt.xlabel('Bug Fixing Time (BFT)', fontsize=12)
plt.ylabel('Densidade', fontsize=12)

# Adicionando uma grade leve
plt.grid(True, linestyle='--', alpha=0.5)

# Ajustar o layout
plt.tight_layout()

# Exibir o gráfico
plt.show()