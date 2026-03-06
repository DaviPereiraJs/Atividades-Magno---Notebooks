# %% [1] IMPORTAÇÕES INICIAIS
import pandas as pd
import requests

# Lembre-se: para o exercício 5.7 funcionar, você precisa ter a biblioteca pyarrow instalada.
# Se não tiver, rode no terminal do VS Code: pip install pyarrow

# %% [2] EXERCÍCIO 5.1
# Ler o arquivo examples/ex1.csv com Pandas e mostrar as 5 primeiras linhas.
print("--- Exercício 5.1 ---")
df_ex1 = pd.read_csv("examples/ex1.csv")
display(df_ex1.head())

# %% [3] EXERCÍCIO 5.2
# examples/ex1.csv não possui header. Carregue atribuindo nomes de colunas e use "message" como índice.
print("--- Exercício 5.2 ---")
nomes_colunas = ["a", "b", "c", "d", "message"]
df_ex1_idx = pd.read_csv("examples/ex1.csv", header=None, names=nomes_colunas, index_col="message")
display(df_ex1_idx.head())

# %% [4] EXERCÍCIO 5.3
# Ler examples/ex3.txt usando um separador baseado em expressão regular (espaços múltiplos).
print("--- Exercício 5.3 ---")
df_ex3 = pd.read_csv("examples/ex3.txt", sep=r"\s+")
display(df_ex3.head())

# %% [5] EXERCÍCIO 5.4
# Carregar examples/ex5.csv tratando "NULL" e "NA" como valores ausentes e mostrar células NaN.
print("--- Exercício 5.4 ---")
df_ex5 = pd.read_csv("examples/ex5.csv", keep_default_na=False, na_values=["NULL", "NA"])
display(df_ex5.isna())

# %% [6] EXERCÍCIO 5.5
# Usar chunksize para ler ex6.csv em pedaços de 500 linhas e computar o top 10 da coluna "key".
print("--- Exercício 5.5 ---")
chunker = pd.read_csv("examples/ex6.csv", chunksize=500)
tot = pd.Series([], dtype='int64')

for piece in chunker:
    # Conta os valores do pedaço atual e soma ao total acumulado
    tot = tot.add(piece["key"].value_counts(), fill_value=0)

# Ordena do maior para o menor e pega os 10 primeiros
tot = tot.sort_values(ascending=False)
display(tot.head(10))

# %% [7] EXERCÍCIO 5.6
# Ler example.json, remover a coluna 'b' e salvar como example_modified.json.
print("--- Exercício 5.6 ---")
df_json = pd.read_json("examples/example.json")

# Corrigido o 'TRUE' para 'True' (padrão Python)
df_json.drop(columns=["b"], inplace=True) 

df_json.to_json("examples/example_modified.json")
print("Arquivo salvo com sucesso em: examples/example_modified.json")

# %% [8] EXERCÍCIO 5.7
# Requisição à API do GitHub, converter em DataFrame e salvar como .parquet
print("--- Exercício 5.7 ---")
url = "https://api.github.com/repos/pandas-dev/pandas/issues"

# Fazendo a requisição GET
resp = requests.get(url)
resp.raise_for_status() # Verifica se deu algum erro de conexão (ex: 404, 500)

# Extraindo os dados e convertendo direto para o DataFrame nas colunas pedidas
data = resp.json()
df_issues = pd.DataFrame(data, columns=["number", "title", "state", "labels"])

# Salvando no formato binário Parquet (mais rápido e leve)
df_issues.to_parquet("examples/issues.parquet")

print("Issues salvas com sucesso em: examples/issues.parquet")
display(df_issues.head())