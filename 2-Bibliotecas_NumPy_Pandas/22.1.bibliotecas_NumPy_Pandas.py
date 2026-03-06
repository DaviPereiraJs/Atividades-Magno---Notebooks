# %% [1] IMPORTAÇÕES E SETUP INICIAL
import numpy as np
import pandas as pd

# Lembrete: Baixe/extraia os arquivos "yahoo_price.pkl" e "atletas_eventos_olimpiadas.csv" 
# e garanta que os caminhos abaixo apontam para a pasta correta no seu projeto.

# %% [2] EXERCÍCIO 1.13.1 (NumPy)
print("--- Exercício 1.13.1 ---")
arr_1 = np.arange(1, 11)
print(f"Array: {arr_1}")
print(f"Dtype: {arr_1.dtype} | Shape: {arr_1.shape} | Ndim: {arr_1.ndim}\n")

# %% [3] EXERCÍCIO 1.13.2 (NumPy)
print("--- Exercício 1.13.2 ---")
arr_2 = np.arange(12).reshape(3, 4)
print("Matriz 3x4:\n", arr_2)
print("Soma de cada linha (axis=1):", arr_2.sum(axis=1))
print("Soma de cada coluna (axis=0):", arr_2.sum(axis=0), "\n")

# %% [4] EXERCÍCIO 1.13.3 (NumPy)
print("--- Exercício 1.13.3 ---")
arr_A = np.array([10, 20, 30, 40, 50])
arr_B = np.array([2, 4, 5, 8, 10])

print("Soma:", arr_A + arr_B)
print("Subtração:", arr_A - arr_B)
print("Multiplicação:", arr_A * arr_B)
print("Divisão:", arr_A / arr_B, "\n")

# %% [5] EXERCÍCIO 1.13.4 (NumPy)
print("--- Exercício 1.13.4 ---")
arr_4x4 = np.arange(1, 17).reshape(4, 4)
print("Matriz original:\n", arr_4x4)
print("\n2ª linha:", arr_4x4[1, :])
print("3ª coluna:", arr_4x4[:, 2])
print("Subarray (2 últimas linhas e colunas):\n", arr_4x4[-2:, -2:], "\n")

# %% [6] EXERCÍCIO 1.13.5 (NumPy - Fórmula ICA)
print("--- Exercício 1.13.5 ---")
T1 = np.array([100, 150, 200, 250])
T2 = np.array([120, 165, 240, 260])

ICA = ((T2 - T1) / T1) * 100
print("Array ICA (Percentual de variação):", ICA)
print("Valor médio de crescimento:", ICA.mean(), "\n")

# %% [7] EXERCÍCIO 2.5.1 (Pandas - Series)
print("--- Exercício 2.5.1 ---")
s_pandas = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
print("Valor associado ao índice 'c':", s_pandas['c'])
print("Tipo de dados (dtype):", s_pandas.dtype)
print("Index da série:", s_pandas.index, "\n")

# %% [8] EXERCÍCIO 2.5.2 e 2.5.3 (Pandas - DataFrame)
print("--- Exercícios 2.5.2 e 2.5.3 ---")
df_pessoas = pd.DataFrame({
    'nome': ['Ana', 'Bruno', 'Carlos', 'Diana'],
    'idade': [23, 35, 19, 42],
    'cidade': ['Fortaleza', 'São Paulo', 'Recife', 'Manaus']
})

print("Duas primeiras linhas:")
display(df_pessoas.head(2))
print("\nColuna cidade como Series:\n", df_pessoas['cidade'])
print("\nIdade média dos participantes:", df_pessoas['idade'].mean())

print("\nDataFrame ordenado pela idade (decrescente):")
display(df_pessoas.sort_values(by='idade', ascending=False))

# %% [9] EXERCÍCIO 2.5.5 (Pandas - Unique e Value Counts)
print("--- Exercício 2.5.5 ---")
s_repetida = pd.Series(['a', 'b', 'a', 'c', 'b', 'b', 'd'])
print("Valores únicos:", s_repetida.unique())
print("Contagem de cada valor:\n", s_repetida.value_counts(), "\n")

# %% [10] CARREGAMENTO DOS DADOS PARA OS EXERCÍCIOS RESTANTES
# Substitua pelos caminhos reais da sua máquina!
caminho_yahoo = "./files/yahoo_price.pkl"
caminho_olimpiadas = "./files/atletas_eventos_olimpiadas.csv"

# Usando um bloco try-except para caso você não tenha os arquivos ainda, o código não quebrar inteiro
try:
    df_yahoo = pd.read_pickle(caminho_yahoo)
    df_olimp = pd.read_csv(caminho_olimpiadas)
    dados_carregados = True
    print("Arquivos carregados com sucesso!")
except FileNotFoundError:
    dados_carregados = False
    print("Arquivos não encontrados. Coloque os datasets nas pastas corretas para rodar as células abaixo.")

# %% [11] EXERCÍCIOS 2.5.6, 2.5.7 e 2.5.8 (Pandas - Yahoo Finance)
if dados_carregados:
    print("--- Exercício 2.5.6 ---")
    display(df_yahoo.head(5))
    df_A = df_yahoo.filter(regex='^A', axis=1) # Regex ^A significa "começa com A"
    print("\nMédia das colunas que começam com 'A':\n", df_A.mean())

    print("\n--- Exercício 2.5.7 ---")
    qtd_antes = len(df_yahoo)
    df_yahoo_limpo = df_yahoo.dropna()
    qtd_depois = len(df_yahoo_limpo)
    print(f"Linhas antes da remoção (com NaN): {qtd_antes}")
    print(f"Linhas depois da remoção (sem NaN): {qtd_depois}")

    print("\n--- Exercício 2.5.8 ---")
    df_yahoo_preenchido = df_yahoo.ffill() # Equivalente a fillna(method="ffill")
    desvios = df_yahoo_preenchido.std()
    print("Top 3 colunas com maior desvio padrão:\n", desvios.sort_values(ascending=False).head(3))

# %% [12] EXERCÍCIOS 3.3.1 ao 3.3.3 (Pandas - Olimpíadas)
if dados_carregados:
    print("--- Exercício 3.3.1 ---")
    media_idade_edicao = df_olimp.groupby('Games')['Age'].mean()
    print("Amostra da média de idade por edição:")
    display(media_idade_edicao.head())

    print("\n--- Exercício 3.3.2 ---")
    media_altura_time = df_olimp.groupby('Team')['Height'].mean()
    time_mais_alto = media_altura_time.idxmax()
    print(f"Time com maior média de altura: {time_mais_alto} ({media_altura_time.max():.2f} cm)")

    print("\n--- Exercício 3.3.3 ---")
    distribuicao_medalhas = df_olimp.dropna(subset=['Medal']).groupby(['Sex', 'Medal']).size()
    display(distribuicao_medalhas)

# %% [13] EXERCÍCIOS 3.3.4 ao 3.3.6 (Pandas - Olimpíadas)
if dados_carregados:
    print("--- Exercício 3.3.4 ---")
    # Filtramos apenas quem ganhou medalha, pegamos o índice da idade máxima agrupado por esporte
    medalhistas = df_olimp.dropna(subset=['Medal'])
    idx_mais_velhos = medalhistas.groupby('Sport')['Age'].idxmax()
    
    # Com os índices em mãos, usamos o .loc para trazer as linhas inteiras
    atletas_mais_velhos = medalhistas.loc[idx_mais_velhos, ['Sport', 'Name', 'Age']]
    print("Amostra dos atletas mais velhos a ganhar medalha por esporte:")
    display(atletas_mais_velhos.head())

    print("\n--- Exercício 3.3.5 ---")
    variabilidade = df_olimp.groupby("Games")["Age"].std()
    print(f"Edição com maior variabilidade de idade: {variabilidade.idxmax()} (Desvio: {variabilidade.max():.2f})")

    print("\n--- Exercício 3.3.6 (Abordagem Otimizada) ---")
    # Identifica a sigla (NOC) dos países que JÁ conquistaram pelo menos 1 ouro
    paises_com_ouro = medalhistas[medalhistas['Medal'] == 'Gold']['NOC'].unique()
    
    # Filtra os medalhistas mantendo apenas os países que NÃO estão na lista dos que tem ouro
    paises_sem_ouro = medalhistas[~medalhistas['NOC'].isin(paises_com_ouro)]
    
    # Conta quantas medalhas esses países têm e pega o Top 5
    top5_sem_ouro = paises_sem_ouro['NOC'].value_counts().head(5)
    print("Top 5 Países (NOC) com mais medalhas que NUNCA ganharam ouro:")
    display(top5_sem_ouro)