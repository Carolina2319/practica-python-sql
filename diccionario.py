# producto = {
#     "nombre": "Hilo",
#     "precio": 1200,
#     "stock": 50
# }

# print(producto["nombre"],":","$",producto["precio"],"quedan",producto["stock"])


productos = [
    {"nombre": "Hilo", "precio": 1200, "stock": 50},
    {"nombre": "Botones", "precio": 800, "stock": 5},
    {"nombre": "Cierre", "precio": 3000, "stock": 2}
]

contador = 0
for producto in productos:
    if producto["stock"] < 10:
        print("Reponer", producto["nombre"])
        contador = contador + 1
        
print("Hay", contador, "productos para reponer")