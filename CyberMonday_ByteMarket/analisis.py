import pandas as pd


def cargar_ventas(ruta):
    ventas = pd.read_csv(ruta)
    ventas["fecha"] = pd.to_datetime(ventas["fecha"])
    return ventas


def calcular_indicadores(ventas):
    ventas = ventas.copy()
    ventas["venta_bruta"] = ventas["unidades"] * ventas["precio_unitario"]
    ventas["monto_descuento"] = ventas["venta_bruta"] * ventas["descuento_pct"] / 100
    ventas["venta_neta"] = ventas["venta_bruta"] - ventas["monto_descuento"]
    return ventas


def resumen_productos(ventas):
    resumen = (
        ventas.groupby(["producto", "categoria"], as_index=False)
        .agg(unidades_vendidas=("unidades", "sum"), ingresos_netos=("venta_neta", "sum"))
        .sort_values("ingresos_netos", ascending=False)
    )
    return resumen


def resumen_categorias(ventas):
    resumen = (
        ventas.groupby("categoria", as_index=False)
        .agg(unidades_vendidas=("unidades", "sum"), ingresos_netos=("venta_neta", "sum"))
        .sort_values("ingresos_netos", ascending=False)
    )
    return resumen


def productos_alta_rotacion(resumen, umbral):
    destacados = resumen.loc[resumen["unidades_vendidas"] >= umbral]
    return destacados