# %% [1] IMPORTAÇÕES E SETUP INICIAL
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração de visualização para gráficos
sns.set_theme(style="whitegrid")

# Carregamento dos dados
# ATENÇÃO: Substitua pelos caminhos reais dos seus arquivos CSV
# df_olimpiadas = pd.read_csv('caminho/athlete_events.csv')
# df_internet = pd.read_csv('caminho/velocidade_banda_larga.csv', delimiter=';')

# Criando um DataFrame de exemplo para a parte de extração de strings (Filmes)
df_filmes = pd.DataFrame({
    'Info_Filme': [
        "1::Toy Story (1995)::Animation|Children's|Comedy",
        "2::Jumanji (1995)::Adventure|Children's|Fantasy"
    ]
})

# %% [2] IDENTIFICANDO DADOS AUSENTES
print("--- Valores nulos por coluna nas Olimpíadas ---")
display(df_olimpiadas.isnull().sum())

# Agrupando por ano (Year) e calculando a porcentagem de idades nulas
nulos_idade_por_ano = df_olimpiadas['Age'].isnull().groupby(df_olimpiadas['Year']).mean() * 100

plt.figure(figsize=(10, 4))
nulos_idade_por_ano.plot(title="Porcentagem de Idades Ausentes por Edição (Ano)", color='red')
plt.ylabel("% de Nulos")
plt.xlabel("Ano da Edição")
plt.show()

# Listar linhas onde 'Weight' é nulo
linhas_peso_ausente = df_olimpiadas[df_olimpiadas['Weight'].isnull()]
print("\n--- Exemplo de linhas com Peso ausente ---")
display(linhas_peso_ausente.head())

# Proporção de idades ausentes agrupadas por Esporte
nulos_idade_esporte = df_olimpiadas['Age'].isnull().groupby(df_olimpiadas['Sport']).mean() * 100
print("\n--- Top 10 esportes com maior falta de dados de idade ---")
display(nulos_idade_esporte.sort_values(ascending=False).head(10))

# %% [3] REMOVENDO E PREENCHENDO DADOS AUSENTES
# Exemplo 1: Remove linhas com Age nula
df_idade_limpa = df_olimpiadas.dropna(subset=['Age'])

# Exemplo 2: Remove todas as linhas com qualquer nulo, mas mantendo as medalhas
mascara_validacao = df_olimpiadas.drop(columns=['Medal']).notnull().all(axis=1)
df_olimpiadas_limpo = df_olimpiadas[mascara_validacao].copy()

# Exercício: Preencher valores vazios na coluna Medal por um valor fixo
df_olimpiadas_limpo['Medal'] = df_olimpiadas_limpo['Medal'].fillna('Sem Medalha')

print("--- Contagem de Medalhas após preenchimento ---")
display(df_olimpiadas_limpo['Medal'].value_counts())

# %% [4] IDENTIFICANDO E REMOVENDO DUPLICADOS
print(f"Duplicados em Olimpíadas: {df_olimpiadas_limpo.duplicated().sum()}")
print(f"Duplicados em Internet: {df_internet.duplicated().sum()}")

# Removendo duplicados definitivamente
df_olimpiadas_limpo.drop_duplicates(inplace=True)
df_internet.drop_duplicates(inplace=True)

# %% [5] DETECTANDO E TRATANDO OUTLIERS (IQR)
# Visualizando Outliers de Idade
plt.figure(figsize=(12, 5))
sns.boxplot(data=df_olimpiadas_limpo, x='Year', y='Age')
plt.title("Distribuição de Idades por Edição das Olimpíadas")
plt.xticks(rotation=45)
plt.show()

# Calculando IQR para a Velocidade de Internet
Q1 = df_internet['Velocidade_Contratada_Mbps'].quantile(0.25)
Q3 = df_internet['Velocidade_Contratada_Mbps'].quantile(0.75)
IQR = Q3 - Q1

limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

# Substituindo (Clip) valores extremos em vez de excluir a linha
df_internet['Velocidade_Contratada_Mbps'] = df_internet['Velocidade_Contratada_Mbps'].clip(upper=limite_superior)

plt.figure(figsize=(12, 5))
sns.boxplot(data=df_internet, x='UF', y='Velocidade_Contratada_Mbps')
plt.title("Velocidade de Internet por Estado (Após Clip de Outliers)")
plt.show()

# %% [6] DISCRETIZAÇÃO DE DADOS (INTERNET)
# Histograma Original
df_internet['Acessos'].plot.hist(bins=30, title="Distribuição de Acessos", figsize=(8,4))
plt.show()

# Agregando total de acessos por município, mês e ano
df_agregado = df_internet.groupby(['Município', 'Mês', 'Ano'])['Acessos'].sum().reset_index()

# Categorizando usando qcut
df_agregado['Categoria_Acessos'] = pd.qcut(df_agregado['Acessos'], q=3, labels=['Baixo', 'Médio', 'Alto'])

df_agregado['Categoria_Acessos'].value_counts().plot.bar(color=['#1f77b4', '#ff7f0e', '#2ca02c'])
plt.title("Total de Acessos Categorizados (Discretização)")
plt.xticks(rotation=0)
plt.show()

# %% [7] EXTRAÇÃO DE DADOS E DUMMIES (FILMES)
# Extrair ano (4 dígitos numéricos entre parênteses)
df_filmes['Ano'] = df_filmes['Info_Filme'].str.extract(r'\((\d{4})\)')

# Quebrar a string no '::' e extrair os gêneros
df_filmes['Generos'] = df_filmes['Info_Filme'].str.split('::').str[2]

# Variáveis indicadoras (One-Hot Encoding)
dummies = df_filmes['Generos'].str.get_dummies(sep='|')

# Juntar ao DataFrame
df_filmes_final = pd.concat([df_filmes, dummies], axis=1)

print("--- Extração de Filmes Completa ---")
display(df_filmes_final)

# %% [8] PRÁTICA FINAL: MAPEAMENTO DE REGIÕES
mapa_regioes = {
    'AC': 'Norte', 'AL': 'Nordeste', 'AP': 'Norte', 'AM': 'Norte', 'BA': 'Nordeste',
    'CE': 'Nordeste', 'DF': 'Centro-Oeste', 'ES': 'Sudeste', 'GO': 'Centro-Oeste',
    'MA': 'Nordeste', 'MT': 'Centro-Oeste', 'MS': 'Centro-Oeste', 'MG': 'Sudeste',
    'PA': 'Norte', 'PB': 'Nordeste', 'PR': 'Sul', 'PE': 'Nordeste', 'PI': 'Nordeste',
    'RJ': 'Sudeste', 'RN': 'Nordeste', 'RS': 'Sul', 'RO': 'Norte', 'RR': 'Norte',
    'SC': 'Sul', 'SP': 'Sudeste', 'SE': 'Nordeste', 'TO': 'Norte'
}

# Aplicando o dicionário na coluna UF usando map
df_internet['Regiao'] = df_internet['UF'].map(mapa_regioes)

print("--- Resultado Final com as Regiões Mapeadas ---")
display(df_internet[['UF', 'Regiao', 'Município']].head())