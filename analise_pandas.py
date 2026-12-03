import pandas as pd


tabela = pd.read_csv(
    "usuarios.csv",
    sep=";"
)

print("Primeiras cinco linhas:")
print(tabela.head())

print("\nQuantidade de usuários:")
print(len(tabela))

print("\nColunas disponíveis:")
print(tabela.columns)