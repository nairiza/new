alias = input("Ingresa tu alias: ").strip()
mensaje = input("Cual es tu mensaje para unirte a la sala: ").strip()

longitud_alias = len(alias)

espacios = 0
for caracter in alias:
    if caracter == " ":
        espacios = espacios + 1

print("--- VERIFICACION DE INGRESO ---")
print("Alias:", alias)

if longitud_alias >= 4 and longitud_alias <= 12 and espacios == 0:
    print("Alias valido: Si")
    etiqueta = alias[:4].upper() + "-" + str(longitud_alias)
    print("Etiqueta:", etiqueta)
    print("Resultado: ACCESO ACEPTADO")
else:
    print("Alias valido: No")
    print("Etiqueta: N/A")
    print("Resultado: ACCESO DENEGADO")

print("Espacios internos:", espacios)

if len(mensaje) > 29:
    vista_mensaje = mensaje[:29] + "..."
else:
    vista_mensaje = mensaje

print("Vista previa del mensaje:", vista_mensaje)