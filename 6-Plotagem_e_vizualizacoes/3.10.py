import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS (Apenas para teste)
# Substitua 'df' pelo seu DataFrame real
# ==========================================
np.random.seed(42)
n_linhas = 500

tipos = ['Bug', 'Melhoria', 'Tarefa', 'Documentação']
# Criando uma lista de 15 nomes fictícios para os Assignees
nomes_desenvolvedores = [f'Dev_{chr(65+i)}' for i in range(15)] 

df = pd.DataFrame({
    'Type': np.random.choice(tipos, size=n_linhas, p=[0.5, 0.3, 0.15, 0.05]),
    'Assignee': np.random.choice(nomes_desenvolvedores, size=n_linhas)
})

# ==========================================
# 2. RESOLUÇÃO DO EXERCÍCIO
# ==========================================

# Passo A: Ajustar o rcParams para o tamanho global da figura (10x5)
# A partir desta linha, qualquer figura criada sem o parâmetro figsize terá 10x5
plt.rcParams['figure.figsize'] = (10, 5)

# Passo B: Criar subplots 1x2 (1 linha, 2 colunas)
# Não precisamos passar figsize aqui pois o rcParams já definiu o padrão
fig, axes = plt.subplots(nrows=1, ncols=2)

# Passo C: (a) Gráfico de barras de Type no axes[0] (esquerda)
contagem_tipos = df['Type'].value_counts()
contagem_tipos.plot(kind='bar', ax=axes[0], color='cornflowerblue', edgecolor='black')

axes[0].set_title('Contagem por Tipo de Issue (Type)')
axes[0].set_ylabel('Quantidade')
axes[0].tick_params(axis='x', rotation=45) # Rotaciona os rótulos do eixo X

# Passo D: (b) Barras horizontais dos 10 principais Assignees no axes[1] (direita)
# Pegamos os top 10 com .head(10) e invertemos a ordem com sort_values(ascending=True) 
# Isso garante que o maior Assignee fique no topo do gráfico de barras horizontais
top_10_assignees = df['Assignee'].value_counts().head(10).sort_values(ascending=True)

top_10_assignees.plot(kind='barh', ax=axes[1], color='mediumseagreen', edgecolor='black')

axes[1].set_title('Top 10 Assignees por Número de Issues')
axes[1].set_xlabel('Quantidade de Issues')

# Ajustar o layout para que os gráficos não fiquem colados ou cortados
plt.tight_layout()

# Passo E: Salvar como PNG com dpi=200
# IMPORTANTE: plt.savefig DEVE vir antes de plt.show(), senão ele salva uma imagem em branco!
caminho_arquivo = './bugfix_summary.png'
plt.savefig(caminho_arquivo, dpi=200, bbox_inches='tight')
print(f"Gráfico salvo com sucesso em: {caminho_arquivo}")

# Exibir o gráfico na tela (ou no output do Jupyter/VS Code)
plt.show()

# Opcional: Resetar o rcParams para o padrão para não afetar futuros gráficos no mesmo notebook
plt.rcdefaults()