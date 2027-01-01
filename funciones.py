def aplicar_descuento (precio, porcentaje):
    descuento = precio * porcentaje/100
    precio_final = precio - descuento
    return precio_final

nuevo = aplicar_descuento(2000,15)
print(nuevo)

print(aplicar_descuento(2000, 30))
print(aplicar_descuento(5000, 10))