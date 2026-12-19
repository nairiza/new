from presentacion.consola import pedir_datos_venta, mostrar_mensaje, mostrar_panel
from logica.servicio import CineServicio

def main():
    # Instanciamos la capa de lógica
    servicio = CineServicio()

    # 1. La presentación pide datos
    titulo, cantidad = pedir_datos_venta()

    # 2. La lógica procesa
    exito, mensaje = servicio.registrar_venta(titulo, cantidad)
    
    # 3. La presentación muestra la respuesta
    mostrar_mensaje(mensaje)

    # 4. Actualizamos y mostramos el panel
    reporte = servicio.obtener_reporte()
    lider = servicio.obtener_lider()
    mostrar_panel(reporte, lider)

if __name__ == "__main__":
    main()