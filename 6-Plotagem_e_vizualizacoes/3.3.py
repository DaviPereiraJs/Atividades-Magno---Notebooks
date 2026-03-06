import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
niveis_prioridade = ['Baixa', 'Média', 'Alta', 'Crítica']
# Criando 200 registros aleatórios com essas prioridades
df = pd.DataFrame({
    'Priority': np.random.choice(niveis_prioridade, size=200, p=[0.5, 0.3, 0.15, 0.05])
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Calcular a contagem de cada prioridade
contagem_prioridade = df['Priority'].value_counts()

# Passo B: Aplicar o estilo grayscale (tons de cinza) exigido
plt.style.use("grayscale")

# Passo C: Criar a figura
plt.figure(figsize=(8, 5))

# Plotar o gráfico de barras usando o próprio Pandas
contagem_prioridade.plot(kind='bar')

# Passo D: Adicionar os rótulos e rotacionar os ticks
plt.title('Contagem por Prioridade', fontsize=14)
plt.xlabel('Nível de Prioridade', fontsize=12)
plt.ylabel('Quantidade', fontsize=12)

# Rotacionando os rótulos do eixo X (ex: 45 graus para facilitar a leitura)
plt.xticks(rotation=45)

# Ajustar o layout para os rótulos não ficarem cortados
plt.tight_layout()

# Exibir o gráfico
plt.show()

# DICA IMPORTANTE: Resetar o estilo para o padrão original
# Se você não fizer isso, todos os próximos gráficos do seu notebook ficarão em preto e branco!
plt.style.use("default")