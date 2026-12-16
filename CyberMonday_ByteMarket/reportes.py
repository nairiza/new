from pathlib import Path


def mostrar_resultados(ventas, productos, categorias, destacados):
    print("\n=== RESULTADOS CYBER MONDAY ===")
    print(f"Pedidos analizados: {len(ventas)}")
    print(f"Unidades vendidas: {ventas['unidades'].sum()}")
    print(f"Venta bruta: S/ {ventas['venta_bruta'].sum():,.2f}")
    print(f"Descuentos: S/ {ventas['monto_descuento'].sum():,.2f}")
    print(f"Ingresos netos: S/ {ventas['venta_neta'].sum():,.2f}")

    print("\n=== PRODUCTOS POR INGRESO NETO ===")
    print(productos.to_string(index=False))

    print("\n=== RESULTADOS POR CATEGORÍA ===")
    print(categorias.to_string(index=False))

    print("\n=== PRODUCTOS DE ALTA ROTACIÓN ===")
    print(destacados.to_string(index=False))


def exportar_reportes(ventas, productos, categorias, destacados, ruta):
    carpeta = Path(ruta)
    carpeta.mkdir(parents=True, exist_ok=True)

    ventas.to_csv(carpeta / "detalle_ventas.csv", index=False, encoding="utf-8-sig")
    productos.to_csv(
        carpeta / "resumen_productos.csv", index=False, encoding="utf-8-sig"
    )
    categorias.to_csv(
        carpeta / "resumen_categorias.csv", index=False, encoding="utf-8-sig"
    )
    destacados.to_csv(
        carpeta / "productos_alta_rotacion.csv", index=False, encoding="utf-8-sig"
    )

    print("\nReportes exportados correctamente.")