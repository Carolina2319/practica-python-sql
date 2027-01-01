mensajes = [
    "¿Qué precio tiene el hilo?",
    "El pedido llegó incompleto",
    "Buen día, ¿abren el sábado?",
    "¿Cuándo sale mi pedido?"
]

for mensaje in mensajes:
    texto = mensaje.lower()

    if "reclamo" in texto or "incompleto" in texto:
        categoria = "reclamo"
    elif "cuándo" in texto or "cuando" in texto or "despachan" in texto or "envío" in texto or "envio" in texto:
        categoria = "estado de pedido"    
    elif "precio" in texto or "cuanto" in texto or "cuánto" in texto or "sale" in texto:
        categoria = "consulta de precio"
    else:
        categoria = "otra"

    print(f"{mensaje} -> {categoria}")