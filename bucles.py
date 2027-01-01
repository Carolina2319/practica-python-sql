precios = [1200, 800, 3000]
total = 0                   # la caja arranca en cero
for precio in precios:
    precio_final = precio*1.10
    total = total + precio_final
print(round(total, 2))


# precios = [1200, 800, 3000]

# for precio in precios:
#     total = 0                   # ahora está adentro
#     precio_final = precio*1.10
#     total += precio_final
# print(round(total, 2))


# proveedores = ["Norte", "Sur", "Centro"]    #practica de bucles

# for proveedor in proveedores:
#     print("Enviando pedido a" , proveedor) 
    
# print("Pedidos enviados")  