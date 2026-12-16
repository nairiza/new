from pathlib import Path
from analisis import (
    cargar_ventas,
    calcular_indicadores,
    resumen_productos,
    resumen_categorias,
    productos_alta_rotacion,
)
from reportes import mostrar_resultados, exportar_reportes


def main():
    base = Path(__file__).resolve().parent
    ruta_datos = base / "data" / "ventas_cyber_monday.csv"
    ruta_salidas = base / "salidas"

    ventas = cargar_ventas(ruta_datos)
    ventas = calcular_indicadores(ventas)
    productos = resumen_productos(ventas)
    categorias = resumen_categorias(ventas)

    umbral = int(input("Unidades mínimas para alta rotación: "))
    if umbral <= 0:
        print("El umbral debe ser mayor que cero.")
        return

    destacados = productos_alta_rotacion(productos, umbral)
    mostrar_resultados(ventas, productos, categorias, destacados)
    exportar_reportes(ventas, productos, categorias, destacados, ruta_salidas)


if __name__ == "__main__":
    main()