from validaciones import (
    buscar_equipo_por_codigo,
    limpiar_texto,
    obtener_estado_texto,
    validar_categoria,
    validar_codigo,
    validar_nombre_equipo,
    validar_nombre_estudiante,
    validar_y_formatear_fecha,
)

CATEGORIAS = ("Laptops", "Adaptadores", "Mouse", "Cables HDMI", "Kits Basicos")
MAX_EQUIPOS = 500


def leer_entrada_segura(mensaje):
    try:
        return input(mensaje)
    except UnicodeError:
        return ""


def obtener_inventario_inicial():
    return [
        {
            "codigo": "LAP-01",
            "nombre": "Laptop Lenovo",
            "categoria": "Laptops",
            "disponible": True,
            "estudiante": "Ninguno",
            "fecha": "-",
        },
        {
            "codigo": "LAP-02",
            "nombre": "Laptop Dell",
            "categoria": "Laptops",
            "disponible": True,
            "estudiante": "Ninguno",
            "fecha": "-",
        },
        {
            "codigo": "MOU-01",
            "nombre": "Mouse Optico",
            "categoria": "Mouse",
            "disponible": True,
            "estudiante": "Ninguno",
            "fecha": "-",
        },
        {
            "codigo": "CAB-01",
            "nombre": "Cable HDMI 2m",
            "categoria": "Cables HDMI",
            "disponible": False,
            "estudiante": "Efren Araujo",
            "fecha": "20/11/2026",
        },
        {
            "codigo": "ADP-01",
            "nombre": "Adaptador USB-C",
            "categoria": "Adaptadores",
            "disponible": True,
            "estudiante": "Ninguno",
            "fecha": "-",
        },
        {
            "codigo": "KIT-01",
            "nombre": "Kit Protoboard Basico",
            "categoria": "Kits Basicos",
            "disponible": True,
            "estudiante": "Ninguno",
            "fecha": "-",
        },
    ]


def registrar_equipo(equipos):
    print("\n--- REGISTRAR NUEVO EQUIPO ---")
    if not isinstance(equipos, list):
        print("[ERROR] Estructura de inventario no valida.")
        return
    if len(equipos) >= MAX_EQUIPOS:
        print(f"[ERROR] Limite maximo de inventario alcanzado ({MAX_EQUIPOS} equipos).")
        return

    while True:
        entrada = limpiar_texto(leer_entrada_segura("Codigo del equipo (ej. LAP-03, '0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        codigo = validar_codigo(entrada)
        if codigo is None:
            print("[ERROR] Codigo invalido. Use 3 a 12 caracteres (letras, numeros o guion interno).")
            continue
        if buscar_equipo_por_codigo(equipos, codigo) is not None:
            print(f"[ERROR] El codigo '{codigo}' ya existe en el inventario.")
            continue
        break

    while True:
        entrada = limpiar_texto(leer_entrada_segura("Nombre del equipo (ej. Laptop HP, '0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        nombre = validar_nombre_equipo(entrada)
        if nombre is None:
            print("[ERROR] Nombre invalido. Use 3 a 22 caracteres seguros con al menos dos letras.")
            continue
        break

    print("Categorias disponibles:", ", ".join(CATEGORIAS))
    while True:
        entrada = limpiar_texto(leer_entrada_segura("Categoria ('0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        categoria_oficial = validar_categoria(entrada, CATEGORIAS)
        if categoria_oficial is None:
            print("[ERROR] Categoria no valida. Ingrese una de las opciones mostradas.")
            continue
        break

    equipos.append({
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria_oficial,
        "disponible": True,
        "estudiante": "Ninguno",
        "fecha": "-",
    })
    print(f"[EXITO] Equipo '{nombre}' ({codigo}) registrado correctamente.")


def registrar_prestamo(equipos):
    print("\n--- REGISTRAR PRESTAMO ---")
    if not isinstance(equipos, list) or not any(
        isinstance(e, dict) and e.get("disponible") for e in equipos
    ):
        print("[AVISO] No hay equipos disponibles para prestar en este momento.")
        return

    while True:
        entrada = limpiar_texto(leer_entrada_segura("Codigo del equipo a prestar ('0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        if not entrada:
            print("[ERROR] El codigo no puede estar vacio ni contener caracteres invalidos.")
            continue
        equipo = buscar_equipo_por_codigo(equipos, entrada)
        if equipo is None:
            print("[ERROR] Equipo no encontrado en el inventario.")
            continue
        if not equipo.get("disponible"):
            print(
                f"[ERROR] El equipo '{equipo['codigo']}' no esta disponible "
                f"(prestado a {equipo['estudiante']})."
            )
            continue
        break

    while True:
        entrada = limpiar_texto(leer_entrada_segura("Nombre del estudiante ('0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        estudiante = validar_nombre_estudiante(entrada)
        if estudiante is None:
            print("[ERROR] Nombre invalido. Use solo letras y espacios (3 a 20 caracteres).")
            continue
        break

    while True:
        entrada = limpiar_texto(leer_entrada_segura("Fecha del prestamo (dd/mm/aaaa, '0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        fecha = validar_y_formatear_fecha(entrada)
        if fecha is None:
            print("[ERROR] Fecha invalida. Use formato estricto dd/mm/aaaa (2020-2100).")
            continue
        break

    equipo["disponible"] = False
    equipo["estudiante"] = estudiante
    equipo["fecha"] = fecha
    print(
        f"[EXITO] Prestamo registrado: {equipo['nombre']} "
        f"asignado a {equipo['estudiante']} el {equipo['fecha']}."
    )


def registrar_devolucion(equipos):
    print("\n--- REGISTRAR DEVOLUCION ---")
    if not isinstance(equipos, list) or not any(
        isinstance(e, dict) and not e.get("disponible") for e in equipos
    ):
        print("[AVISO] No hay equipos prestados pendientes de devolucion.")
        return

    while True:
        entrada = limpiar_texto(leer_entrada_segura("Codigo del equipo a devolver ('0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        if not entrada:
            print("[ERROR] El codigo no puede estar vacio ni contener caracteres invalidos.")
            continue
        equipo = buscar_equipo_por_codigo(equipos, entrada)
        if equipo is None:
            print("[ERROR] Equipo no encontrado en el inventario.")
            continue
        if equipo.get("disponible"):
            print("[ERROR] El equipo ya se encuentra disponible en el laboratorio.")
            continue
        break

    equipo["disponible"] = True
    equipo["estudiante"] = "Ninguno"
    equipo["fecha"] = "-"
    print(
        f"[EXITO] Equipo '{equipo['nombre']}' ({equipo['codigo']}) "
        "devuelto y disponible nuevamente."
    )


def listar_inventario(equipos):
    print("\n--- INVENTARIO ACTUAL DEL LABORATORIO ---")
    if not isinstance(equipos, list) or not equipos:
        print("No hay equipos registrados.")
        return

    encabezado = (
        f"{'Codigo':<12} | {'Nombre':<22} | {'Categoria':<14} | "
        f"{'Estado':<14} | {'Estudiante':<20} | {'Fecha':<10}"
    )
    print(encabezado)
    print("-" * len(encabezado))

    for equipo in equipos:
        if not isinstance(equipo, dict):
            continue
        estado = obtener_estado_texto(equipo.get("disponible", False))
        print(
            f"{str(equipo.get('codigo', '-'))[:12]:<12} | "
            f"{str(equipo.get('nombre', '-'))[:22]:<22} | "
            f"{str(equipo.get('categoria', '-'))[:14]:<14} | "
            f"{estado:<14} | "
            f"{str(equipo.get('estudiante', '-'))[:20]:<20} | "
            f"{str(equipo.get('fecha', '-'))[:10]:<10}"
        )


def consultar_disponibilidad_categoria(equipos):
    print("\n--- CONSULTAR DISPONIBILIDAD POR CATEGORIA ---")
    if not isinstance(equipos, list) or not equipos:
        print("No hay equipos registrados.")
        return

    print("Categorias disponibles:", ", ".join(CATEGORIAS))
    while True:
        entrada = limpiar_texto(leer_entrada_segura("Ingrese la categoria a consultar ('0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        categoria_oficial = validar_categoria(entrada, CATEGORIAS)
        if categoria_oficial is None:
            print("[ERROR] Categoria no valida. Ingrese una de las opciones mostradas.")
            continue
        break

    encontrados = [
        equipo for equipo in equipos
        if isinstance(equipo, dict) and equipo.get("categoria") == categoria_oficial
    ]
    if not encontrados:
        print(f"No existen equipos registrados en la categoria '{categoria_oficial}'.")
        return

    print(f"\nEquipos en categoria: {categoria_oficial}")
    disponibles = 0
    for equipo in encontrados:
        estado = obtener_estado_texto(equipo.get("disponible", False))
        print(f"- {equipo['codigo']} | {equipo['nombre']} | {estado}")
        if equipo.get("disponible"):
            disponibles += 1

    print(f"\nTotal de equipos: {len(encontrados)}")
    print(f"Disponibles:      {disponibles}")
    print(f"Prestados:        {len(encontrados) - disponibles}")