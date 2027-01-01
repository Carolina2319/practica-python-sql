import pandas as pd

productos = pd.read_csv("productos.csv")
print(productos)

caros = productos[productos["precio"] > 1000]
print(caros)

total_unidades = productos["stock"].sum()
print(total_unidades)
