import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
df = pd.DataFrame({
    'NoComments': np.random.poisson(lam=3, size=200),     # Simulando qtde de comentários
    'NoAttachments': np.random.poisson(lam=1, size=200)   # Simulando qtde de anexos
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Criar a grade 1x2 (1 linha, 2 colunas) com os eixos X e Y compartilhados
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(12, 5), sharex=True, sharey=True)

# Passo B: Plotar o primeiro histograma (NoComments) no eixo 0
axes[0].hist(df['NoComments'], bins=10, alpha=0.7, color='skyblue', edgecolor='black')
axes[0].set_title('Distribuição de Comentários (NoComments)')
axes[0].set_xlabel('Número de Comentários')
axes[0].set_ylabel('Frequência')

# Passo C: Plotar o segundo histograma (NoAttachments) no eixo 1
axes[1].hist(df['NoAttachments'], bins=10, alpha=0.7, color='lightcoral', edgecolor='black')
axes[1].set_title('Distribuição de Anexos (NoAttachments)')
axes[1].set_xlabel('Número de Anexos')
# Não precisamos do set_ylabel aqui pois o eixo Y é compartilhado (sharey=True)

# Adicionando um título geral para a figura
plt.suptitle('Subplots: Distribuição de Interações', fontsize=14, fontweight='bold')

# Ajustar o layout para não ficar nada sobreposto
plt.tight_layout()

# Exibir o gráfico
plt.show()