import pandas as pd
from itertools import combinations

df = pd.read_csv(
    "data/raw/Ocupados.CSV",
    sep=";",
    encoding="latin-1"
)

print("Registros:", len(df))
print("REGIS únicos:", df["REGIS"].nunique())
print("REGIS duplicados:", df["REGIS"].duplicated().sum())

identificadores = [
    "PERIODO",
    "DIRECTORIO",
    "SECUENCIA_P",
    "HOGAR",
    "ORDEN",
    "REGIS"
]

print("Combinaciones únicas:",
      df[identificadores].drop_duplicates().shape[0])

print("Total de registros:", len(df))


columnas = [
    "PERIODO",
    "DIRECTORIO",
    "SECUENCIA_P",
    "HOGAR",
    "ORDEN",
    "REGIS"
]

for n in range(1, len(columnas) + 1):
    for grupo in combinations(columnas, n):
        cantidad = df[list(grupo)].drop_duplicates().shape[0]

        if cantidad == len(df):
            print("Primera combinación única:", grupo)
            break
    else:
        continue
    break

pk_columns = [
    'DIRECTORIO',
    'SECUENCIA_P',
    'ORDEN'
]

print("Valores nulos:")
print(df[pk_columns].isnull().sum())

print("\nCombinaciones duplicadas:")
print(df.duplicated(subset=pk_columns).sum())