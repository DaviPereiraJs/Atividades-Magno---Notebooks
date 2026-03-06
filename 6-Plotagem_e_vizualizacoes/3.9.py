import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
datas = pd.date_range(start='2023-01-01', end='2023-12-31', periods=800)
# Criando prioridades onde Baixa, Média e Alta são mais frequentes que Crítica
prioridades = np.random.choice(['Baixa', 'Média', 'Alta', 'Crítica'], size=800, p=[0.4, 0.35, 0.2, 0.05])

df = pd.DataFrame({
    'CreationDate': datas,
    'Priority': prioridades
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Garantir que a data é tipo datetime e colocá-la no índice (para o resample funcionar)
df['CreationDate'] = pd.to_datetime(df['CreationDate'])
df_idx = df.set_index('CreationDate')

# Passo B: Descobrir as 3 prioridades mais frequentes
# value_counts() ordena da mais frequente para a menos. O .head(3) pega as top 3.
# O .index.tolist() extrai apenas os nomes (ex: ['Baixa', 'Média', 'Alta'])
top_3_prioridades = df['Priority'].value_counts().head(3).index.tolist()

# Passo C: Criar a figura e o Axes onde todas as linhas serão plotadas
fig, ax = plt.subplots(figsize=(12, 6))

# Definindo 3 estilos de linha diferentes exigidos pelo exercício
# '-' = linha contínua, '--' = tracejada, '-.' = traço e ponto
estilos_linha = ['-', '--', '-.']
cores = ['#1f77b4', '#ff7f0e', '#2ca02c']

# Passo D: Loop para plotar a linha de cada uma das 3 prioridades
for i, prioridade in enumerate(top_3_prioridades):
    # 1. Filtra os dados apenas para a prioridade atual do loop
    df_temp = df_idx[df_idx['Priority'] == prioridade]
    
    # 2. Reamostra por mês ('ME') e conta a quantidade (.size())
    contagem_mensal = df_temp.resample('ME').size()
    
    # 3. Plota a linha no Axes 'ax'
    ax.plot(
        contagem_mensal.index, 
        contagem_mensal.values, 
        label=f"{prioridade} (Top {i+1})", 
        linestyle=estilos_linha[i], 
        color=cores[i],
        marker='o',         # Bolinhas nos pontos para facilitar a leitura
        linewidth=2
    )

# Passo E: Adicionar a legenda na "melhor" posição automática
ax.legend(loc="best", title="Prioridades Frequentes", fontsize=10)

# Passo F: Formatação e rótulos legíveis
ax.set_title("Contagem Mensal de Issues pelas 3 Prioridades mais Frequentes", fontsize=14)
ax.set_xlabel("Mês de Criação", fontsize=12)
ax.set_ylabel("Quantidade de Issues", fontsize=12)

# Rotacionando os ticks (rótulos do eixo X) em 45 graus para ficarem legíveis
plt.xticks(rotation=45)

# Opcional: Formatando o eixo X para mostrar apenas Mês e Ano (ex: Jan-2023)
formato_data = mdates.DateFormatter('%b-%Y')
ax.xaxis.set_major_formatter(formato_data)

# Grade fina para ajudar na leitura dos valores
ax.grid(True, linestyle=':', alpha=0.7)

# Ajustar o layout para as datas não cortarem
plt.tight_layout()

# Exibir o gráfico
plt.show()