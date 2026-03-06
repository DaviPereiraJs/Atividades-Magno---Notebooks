import pandas as pd
from IPython.display import display

# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS
# ==========================================
# DataFrame da esquerda (l): chave 'lk' com duplicidade na letra 'A' (Muitos / 'm')
l = pd.DataFrame({
    'lk': ['A', 'B', 'C', 'A'], 
    'v': [1, 2, 3, 4]
})

# DataFrame da direita (r): chave 'rk' sem duplicidade (Um / '1'), com a letra 'D' exclusiva
r = pd.DataFrame({
    'rk': ['A', 'B', 'D'], 
    'v': [10, 20, 30]
})

print("Tabela Esquerda (l):")
display(l)
print("\nTabela Direita (r):")
display(r)

# ==========================================
# 2. RESOLUÇÃO DAS TAREFAS
# ==========================================

print("\n--- 1 e 2. Merge com suffixes e indicator ---")
# Usamos how='outer' para forçar a aparição de registros left_only e right_only
merge_auditado = pd.merge(
    l, r, 
    left_on="lk", right_on="rk", 
    how="outer", 
    suffixes=("_L", "_R"), 
    indicator=True
)
display(merge_auditado)

print("\nContagem do indicador de merge:")
# O Pandas cria automaticamente a coluna '_merge' quando usamos indicator=True
display(merge_auditado['_merge'].value_counts())


print("\n--- 3. Validação de Cardinalidade (validate) ---")

# Teste 1: validate='m:1' (Muitos-para-Um)
# Funciona perfeitamente porque 'l' tem chaves duplicadas, mas 'r' tem chaves únicas
try:
    teste_m1 = pd.merge(l, r, left_on="lk", right_on="rk", validate="m:1")
    print("Sucesso: O merge validate='m:1' rodou sem erros, pois a tabela da direita só tem chaves únicas.")
except Exception as e:
    print(f"Erro: {e}")

# Teste 2: Forçando um erro no 'm:1'
# Vamos criar um 'r_duplicado' com a chave 'A' repetida para quebrar a regra do "Um"
r_duplicado = pd.DataFrame({'rk': ['A', 'A', 'B'], 'v': [10, 15, 20]})

try:
    print("\nTentando validate='m:1' com tabela da direita duplicada...")
    pd.merge(l, r_duplicado, left_on="lk", right_on="rk", validate="m:1")
except Exception as e:
    # Captura o erro do Pandas e exibe na tela para você ver o que acontece
    print(f"MergeError Capturado: {e}")

# Teste 3: validate='m:m' (Muitos-para-Muitos)
try:
    print("\nTentando validate='m:m' com a mesma tabela duplicada...")
    pd.merge(l, r_duplicado, left_on="lk", right_on="rk", validate="m:m")
    print("Sucesso: O merge validate='m:m' permite duplicatas de ambos os lados!")
except Exception as e:
    print(f"Erro: {e}")