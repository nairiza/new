# =====================================================
# LABTECH - ARQUITECTURA MVC
# SISTEMA DE CONTROL DE PRESTAMOS
# =====================================================
from datetime import datetime

# MODELO: INVENTARIO INICIAL
equipos = [
    {
        "codigo": "LAP-01",
        "nombre": "Laptop Lenovo",
        "categoria": "Laptops",
        "disponible": True,
        "estudiante": "Ninguno",
        "fecha": ""
    },
    {
        "codigo": "MOU-01",
        "nombre": "Mouse Óptico",
        "categoria": "Mouse",
        "disponible": True,
        "estudiante": "Ninguno",
        "fecha": ""
    },
    {
        "codigo": "CAB-01",
        "nombre": "Cable HDMI 2m",
        "categoria": "Cables",
        "disponible": False,
        "estudiante": "Efrén Araujo",
        "fecha": ""
    },
    {
        "codigo": "LAPTOP DELL",
        "nombre": "Laptop Dell",
        "categoria": "Laptops",
        "disponible": True,
        "estudiante": "Ninguno",
        "fecha": ""
    }
]

categorias = ["Laptops", "Mouse", "Cables", "Adaptadores"]


# =====================================================
# OPCION 1: REGISTRAR NUEVO EQUIPO
# =====================================================

def registrar_equipo():
    print("\n--- REGISTRAR NUEVO EQUIPO ---")

    codigo = input("Código del equipo (ej. LAP-02): ").strip().upper()

    if any(e["codigo"] == codigo for e in equipos):
        print("[ERROR] El código ya existe.")
        return

    nombre = input("Nombre del equipo (ej. Laptop Dell): ").strip()

    print("Categorías:", ", ".join(categorias))
    categoria = input("Categoría (Laptops, Mouse, Cables, Adaptadores): ").strip()

    categoria_real = next(
        (c for c in categorias if c.lower() == categoria.lower()),
        None
    )

    if not codigo or not nombre or categoria_real is None:
        print("[ERROR] Datos incorrectos o incompletos.")
        return

    equipos.append({
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria_real,
        "disponible": True,
        "estudiante": "Ninguno",
        "fecha": ""
    })

    print(f"\n[ÉXITO] Equipo '{nombre}' registrado exitosamente.")


# =====================================================
# OPCION 2: REGISTRAR PRESTAMO
# =====================================================

def registrar_prestamo():
    print("\n--- REGISTRAR PRÉSTAMO ---")

    codigo = input("Código del equipo a prestar: ").strip().upper()

    equipo = next((e for e in equipos if e["codigo"] == codigo), None)

    if equipo is None:
        print("[ERROR] Equipo no encontrado.")
        return

    if not equipo["disponible"]:
        print("[ERROR] El equipo no está disponible.")
        return

    estudiante = input("Nombre del estudiante: ").strip()

    if not estudiante:
        print("[ERROR] Debe ingresar el nombre del estudiante.")
        return

    fecha = input("Fecha del préstamo (dd/mm/aaaa): ").strip()

    try:
        datetime.strptime(fecha, "%d/%m/%Y")
    except ValueError:
        print("[ERROR] Fecha incorrecta. Use dd/mm/aaaa.")
        return

    equipo["disponible"] = False
    equipo["estudiante"] = estudiante
    equipo["fecha"] = fecha

    print(
        f"\n[ÉXITO] Préstamo registrado: {equipo['nombre']} "
        f"asignado a {estudiante}."
    )


# =====================================================
# OPCION 3: REGISTRAR DEVOLUCION
# =====================================================

def registrar_devolucion():
    print("\n--- REGISTRAR DEVOLUCIÓN ---")

    codigo = input("Código del equipo a devolver: ").strip().upper()

    equipo = next((e for e in equipos if e["codigo"] == codigo), None)

    if equipo is None:
        print("[ERROR] Equipo no encontrado.")
        return

    if equipo["disponible"]:
        print("[ERROR] El equipo ya se encuentra disponible.")
        return

    nombre = equipo["nombre"]

    equipo["disponible"] = True
    equipo["estudiante"] = "Ninguno"
    equipo["fecha"] = ""

    print(
        f"\n[ÉXITO] Equipo '{nombre}' devuelto "
        "y disponible nuevamente."
    )


# =====================================================
# OPCION 4: LISTAR INVENTARIO Y DISPONIBILIDAD
# =====================================================

def listar_inventario():
    print("\n--- INVENTARIO ACTUAL DEL LABORATORIO ---")

    print(
        f"{'Código':<15} | {'Nombre':<20} | "
        f"{'Categoría':<12} | {'Estado':<15} | {'Estudiante':<20}"
    )

    print("-" * 95)

    for e in equipos:

        estado = "Disponible" if e["disponible"] else "No Disponible"

        print(
            f"{e['codigo']:<15} | "
            f"{e['nombre']:<20} | "
            f"{e['categoria']:<12} | "
            f"{estado:<15} | "
            f"{e['estudiante']:<20}"
        )


# =====================================================
# OPCION 5: CONSULTAR DISPONIBILIDAD POR CATEGORIA
# =====================================================

def consultar_categoria():
    print("\n--- CONSULTAR DISPONIBILIDAD POR CATEGORÍA ---")

    print("Categorías:", ", ".join(categorias))

    categoria = input("Ingrese la categoría: ").strip()

    categoria_real = next(
        (c for c in categorias if c.lower() == categoria.lower()),
        None
    )

    if categoria_real is None:
        print("[ERROR] Categoría no válida.")
        return

    encontrados = [
        e for e in equipos
        if e["categoria"] == categoria_real
    ]

    if not encontrados:
        print("No existen equipos en esta categoría.")
        return

    print(f"\nEquipos de la categoría: {categoria_real}")

    disponibles = 0

    for e in encontrados:
        estado = "Disponible" if e["disponible"] else "No Disponible"

        print(f"{e['codigo']} | {e['nombre']} | {estado}")

        if e["disponible"]:
            disponibles += 1

    print(f"\nTotal de equipos: {len(encontrados)}")
    print(f"Disponibles: {disponibles}")
    print(f"Prestados: {len(encontrados) - disponibles}")


# =====================================================
# CONTROLADOR: MENU PRINCIPAL
# =====================================================

def menu_principal():

    while True:

        print("\n" + "=" * 60)
        print("     LABTECH (ARQUITECTURA MVC) - CONTROL DE PRÉSTAMOS")
        print("=" * 60)

        print("1. Registrar Nuevo Equipo")
        print("2. Registrar Préstamo de Equipo")
        print("3. Registrar Devolución de Equipo")
        print("4. Listar Inventario y Disponibilidad")
        print("5. Consultar Disponibilidad por Categoría")
        print("6. Salir del Programa")

        print("-" * 60)

        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == "1":
            registrar_equipo()

        elif opcion == "2":
            registrar_prestamo()

        elif opcion == "3":
            registrar_devolucion()

        elif opcion == "4":
            listar_inventario()

        elif opcion == "5":
            consultar_categoria()

        elif opcion == "6":
            print("\n[ÉXITO] Gracias por utilizar LABTECH.")
            print("Saliendo del programa...")
            break

        else:
            print("\n[ERROR] Seleccione una opción válida del 1 al 6.")


# =====================================================
# EJECUCION DEL PROGRAMA
# =====================================================

if __name__ == "__main__":
    menu_principal()