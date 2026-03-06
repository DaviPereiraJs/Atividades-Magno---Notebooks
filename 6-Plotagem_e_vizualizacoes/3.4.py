import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
prioridades = ['Baixa', 'Média', 'Alta', 'Crítica']
status_lista = ['Aberto', 'Em Andamento', 'Fechado']

# Criando 300 registros aleatórios
df = pd.DataFrame({
    'Priority': np.random.choice(prioridades, size=300),
    'Status': np.random.choice(status_lista, size=300)
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Criar o crosstab normalizado pelas linhas ('index')
# Isso transforma as contagens em percentuais (de 0.0 a 1.0) para cada Prioridade
crosstab_perc = pd.crosstab(df['Priority'], df['Status'], normalize='index')

# Passo B: Criar a figura
fig, ax = plt.subplots(figsize=(10, 6))

# Passo C: Plotar o gráfico de barras empilhadas (stacked=True)
# Usando o colormap 'viridis' para dar um contraste legal nas categorias
crosstab_perc.plot(kind='bar', stacked=True, ax=ax, colormap='viridis', edgecolor='black', alpha=0.85)

# Adicionando títulos e rótulos
plt.title('Proporção de Status dentro de cada Prioridade', fontsize=14, pad=15)
plt.xlabel('Prioridade', fontsize=12)
plt.ylabel('Proporção (0.0 a 1.0)', fontsize=12)

# Rotacionando os rótulos do eixo X (0 graus para mantê-los retos, caso os nomes sejam curtos)
plt.xticks(rotation=0)

# Passo D: Adicionando a Legenda
# bbox_to_anchor move a legenda para fora do gráfico para não tampar as barras
plt.legend(title='Status', bbox_to_anchor=(1.02, 1), loc='upper left')

# Passo E: Adicionando a grade (apenas no eixo Y para não poluir o gráfico)
plt.grid(True, axis='y', linestyle='--', alpha=0.6)

# Ajustar o layout para que a legenda não fique cortada ao salvar/exibir
plt.tight_layout()

# Exibir o gráfico
plt.show()