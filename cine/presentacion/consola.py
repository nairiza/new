def pedir_datos_venta():
    print("\n--- VENTA DE BOLETOS ---")
    titulo = input("Título de la película: ").strip()
    try:
        cantidad = int(input("Cantidad de boletos a comprar: "))
        return titulo, cantidad
    except ValueError:
        return titulo, -1  # Retorna -1 para que la lógica lo rechace

def mostrar_mensaje(mensaje):
    print(mensaje)

def mostrar_panel(reporte, lider):
    print("\n=== PANEL ACTUALIZADO ===")
    for linea in reporte:
        print(linea)
    if lider:
        print(f"\n{lider}")