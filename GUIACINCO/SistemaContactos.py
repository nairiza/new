import os
import struct
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RUTA_TEXTO = os.path.join(BASE_DIR, "contactos.txt")
RUTA_BINARIO = os.path.join(BASE_DIR, "contactos.bin")
RUTA_LOG = os.path.join(BASE_DIR, "operaciones.log")

ENCABEZADO_CSV = "ID,Nombre,Telefono"
FIRMA_BINARIA = b"CNTC"
FORMATO_REGISTRO = struct.Struct("<I30s10s") 
TAMANO_CABECERA = len(FIRMA_BINARIA)
TAMANO_REGISTRO = FORMATO_REGISTRO.size


def limpiar_texto(texto):
    return " ".join(texto.strip().split())


def registrar_evento(evento, detalle):
    marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(RUTA_LOG, "a", encoding="utf-8") as archivo:
            archivo.write(f"{marca_tiempo} | {evento} | {detalle}\n")
    except OSError:
        pass


def validar_id(texto):
    limpio = limpiar_texto(texto)
    if not (limpio.isascii() and limpio.isdecimal()):
        return None
    valor = int(limpio)
    if 1 <= valor <= 999999:
        return valor
    return None


def validar_nombre(texto):
    limpio = limpiar_texto(texto)
    if not (2 <= len(limpio) <= 28):
        return None
    if len(limpio.encode("utf-8")) > 30:
        return None
    if not all(caracter.isalpha() or caracter == " " for caracter in limpio):
        return None
    if not any(caracter.isalpha() for caracter in limpio):
        return None
    return limpio.title()


def validar_telefono(texto):
    limpio = limpiar_texto(texto)
    if len(limpio) == 9 and limpio.isascii() and limpio.isdecimal() and limpio.startswith("9"):
        return limpio
    return None


def validar_entero_rango(texto, minimo, maximo):
    limpio = limpiar_texto(texto)
    if not (limpio.isascii() and limpio.isdecimal()):
        return None
    valor = int(limpio)
    if minimo <= valor <= maximo:
        return valor
    return None


def cargar_contactos_texto():
    if not os.path.isfile(RUTA_TEXTO): 
        return [], 0, "NO_EXISTE"

    contactos = []
    lineas_invalidas = 0
    ids_vistos = set()

    try:
        with open(RUTA_TEXTO, "r", encoding="utf-8") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                contenido = linea.strip()
                if not contenido:
                    continue
                if numero_linea == 1 and contenido.lower() == ENCABEZADO_CSV.lower():
                    continue
                partes = contenido.split(",")
                if len(partes) != 3:
                    lineas_invalidas += 1
                    continue
                id_valido = validar_id(partes[0])
                nombre_valido = validar_nombre(partes[1])
                telefono_valido = validar_telefono(partes[2])
                if (
                    id_valido is None
                    or nombre_valido is None
                    or telefono_valido is None
                    or id_valido in ids_vistos
                ):
                    lineas_invalidas += 1
                    continue
                ids_vistos.add(id_valido)
                contactos.append({
                    "id": id_valido,
                    "nombre": nombre_valido,
                    "telefono": telefono_valido,
                })
        return contactos, lineas_invalidas, "OK"
    except PermissionError:
        print("[ERROR] Permiso denegado al acceder a contactos.txt.")
        registrar_evento("ERROR_LECTURA", "PermissionError en contactos.txt")
    except UnicodeDecodeError:
        print("[ERROR] Codificacion invalida en contactos.txt. Se requiere UTF-8.")
        registrar_evento("ERROR_LECTURA", "UnicodeDecodeError en contactos.txt")
    except OSError as error:
        print(f"[ERROR] Error de entrada/salida al leer contactos.txt: {error}")
        registrar_evento("ERROR_LECTURA", f"OSError en contactos.txt: {error}")
    return [], 0, "ERROR"


def imprimir_tabla_contactos(contactos):
    encabezado = f"{'ID':<8} | {'Nombre':<28} | {'Telefono':<10}"
    print(encabezado)
    print("-" * len(encabezado))
    for contacto in contactos:
        print(f"{contacto['id']:<8} | {contacto['nombre']:<28} | {contacto['telefono']:<10}")


def solicitar_contacto(ids_existentes, telefonos_existentes):
    while True:
        entrada = limpiar_texto(input("ID (1-999999, '0' para cancelar): "))
        if entrada == "0":
            return None
        id_contacto = validar_id(entrada)
        if id_contacto is None:
            print("[ERROR] ID invalido. Ingrese un numero entero entre 1 y 999999.")
            continue
        if id_contacto in ids_existentes:
            print(f"[ERROR] El ID {id_contacto} ya existe. Ingrese uno diferente.")
            continue
        break

    while True:
        entrada = limpiar_texto(input("Nombre completo ('0' para cancelar): "))
        if entrada == "0":
            return None
        nombre = validar_nombre(entrada)
        if nombre is None:
            print("[ERROR] Nombre invalido. Use solo letras y espacios (2 a 28 caracteres, sin comas).")
            continue
        break

    while True:
        entrada = limpiar_texto(input("Telefono movil (9 digitos inicia en 9, '0' para cancelar): "))
        if entrada == "0":
            return None
        telefono = validar_telefono(entrada)
        if telefono is None:
            print("[ERROR] Telefono invalido. Debe iniciar con 9 y tener exactamente 9 digitos.")
            continue
        if telefono in telefonos_existentes:
            print(f"[ERROR] El telefono {telefono} ya esta registrado.")
            continue
        break

    return {"id": id_contacto, "nombre": nombre, "telefono": telefono}


def crear_archivo_texto():
    print("\n--- CREAR / SOBRESCRIBIR ARCHIVO DE TEXTO (MODO 'w') ---")
    if os.path.isfile(RUTA_TEXTO):
        print("[AVISO] El archivo contactos.txt ya existe. El modo 'w' reemplazara su contenido.")
        while True:
            confirmar = limpiar_texto(input("¿Desea sobrescribirlo? (s/n): ")).lower()
            if confirmar == "n":
                print("[AVISO] Operacion cancelada. El archivo previo se conserva intacto.")
                return
            if confirmar == "s":
                break
            print("[ERROR] Responda unicamente con 's' o 'n'.")

    while True:
        entrada = limpiar_texto(input("Cantidad de contactos iniciales a registrar (1-50, '0' cancelar): "))
        if entrada == "0":
            print("[AVISO] Operacion cancelada.")
            return
        cantidad = validar_entero_rango(entrada, 1, 50)
        if cantidad is None:
            print("[ERROR] Ingrese un numero entero entre 1 y 50.")
            continue
        break

    nuevos = []
    ids_locales = set()
    telefonos_locales = set()

    for indice in range(1, cantidad + 1):
        print(f"\nRegistro {indice} de {cantidad}:")
        contacto = solicitar_contacto(ids_locales, telefonos_locales)
        if contacto is None:
            print("[AVISO] Creacion cancelada. No se modifico contactos.txt.")
            return
        ids_locales.add(contacto["id"])
        telefonos_locales.add(contacto["telefono"])
        nuevos.append(contacto)

    try:
        with open(RUTA_TEXTO, "w", encoding="utf-8") as archivo:
            archivo.write(ENCABEZADO_CSV + "\n")
            for contacto in nuevos:
                archivo.write(f"{contacto['id']},{contacto['nombre']},{contacto['telefono']}\n")
        registrar_evento("ESCRITURA_W", f"{len(nuevos)} registros guardados en contactos.txt")
        print(f"\n[EXITO] Archivo creado con {len(nuevos)} registro(s) en: {RUTA_TEXTO}")
    except PermissionError:
        print("[ERROR] Permiso denegado al escribir contactos.txt.")
        registrar_evento("ERROR_ESCRITURA", "PermissionError en modo w")
    except OSError as error:
        print(f"[ERROR] No se pudo escribir contactos.txt: {error}")
        registrar_evento("ERROR_ESCRITURA", f"OSError en modo w: {error}")


def leer_archivo_linea_por_linea():
    print("\n--- LECTURA LINEA POR LINEA DE CONTACTOS (MODO 'r') ---")
    if not os.path.isfile(RUTA_TEXTO):
        print("[AVISO] El archivo contactos.txt aun no existe. Use la opcion 1 o 3 primero.")
        return

    try:
        lineas_totales = 0
        contactos = []
        lineas_invalidas = 0
        ids_vistos = set()

        with open(RUTA_TEXTO, "r", encoding="utf-8") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                contenido = linea.strip()
                if not contenido:
                    continue
                lineas_totales += 1
                if numero_linea == 1 and contenido.lower() == ENCABEZADO_CSV.lower():
                    continue
                partes = contenido.split(",")
                if len(partes) != 3:
                    lineas_invalidas += 1
                    continue
                id_valido = validar_id(partes[0])
                nombre_valido = validar_nombre(partes[1])
                telefono_valido = validar_telefono(partes[2])
                if (
                    id_valido is None
                    or nombre_valido is None
                    or telefono_valido is None
                    or id_valido in ids_vistos
                ):
                    lineas_invalidas += 1
                    continue
                ids_vistos.add(id_valido)
                contactos.append({
                    "id": id_valido,
                    "nombre": nombre_valido,
                    "telefono": telefono_valido,
                })

        if not contactos:
            print("[AVISO] El archivo no contiene registros validos.")
        else:
            imprimir_tabla_contactos(contactos)
            print(f"\nTotal de registros validos: {len(contactos)}")
            print(f"Tamano del archivo en disco: {os.path.getsize(RUTA_TEXTO)} bytes")

        if lineas_invalidas > 0:
            print(f"[AVISO] Se omitieron {lineas_invalidas} linea(s) con formato corrupto o duplicado.")
        registrar_evento("LECTURA_R", f"{len(contactos)} registros leidos ({lineas_totales} lineas no vacias)")
    except PermissionError:
        print("[ERROR] Permiso denegado al leer contactos.txt.")
    except UnicodeDecodeError:
        print("[ERROR] El archivo contactos.txt no puede decodificarse como UTF-8.")
    except OSError as error:
        print(f"[ERROR] Fallo al leer contactos.txt: {error}")


def agregar_contacto_sin_sobrescribir():
    print("\n--- AGREGAR NUEVO CONTACTO SIN SOBRESCRIBIR (MODO 'a') ---")
    contactos, lineas_invalidas, estado = cargar_contactos_texto()
    if estado == "ERROR":
        return

    if lineas_invalidas > 0:
        print(f"[AVISO] Se detectaron {lineas_invalidas} linea(s) malformadas en el archivo existente.")

    ids_existentes = {c["id"] for c in contactos}
    telefonos_existentes = {c["telefono"] for c in contactos}

    contacto = solicitar_contacto(ids_existentes, telefonos_existentes)
    if contacto is None:
        print("[AVISO] Operacion cancelada.")
        return

    requiere_encabezado = not os.path.isfile(RUTA_TEXTO) or os.path.getsize(RUTA_TEXTO) == 0

    try:
        with open(RUTA_TEXTO, "a", encoding="utf-8") as archivo:
            if requiere_encabezado:
                archivo.write(ENCABEZADO_CSV + "\n")
            archivo.write(f"{contacto['id']},{contacto['nombre']},{contacto['telefono']}\n")
        registrar_evento("AGREGAR_A", f"ID {contacto['id']} - {contacto['nombre']}")
        print(f"[EXITO] Contacto '{contacto['nombre']}' agregado al final de contactos.txt.")
    except PermissionError:
        print("[ERROR] Permiso denegado al modificar contactos.txt.")
        registrar_evento("ERROR_ESCRITURA", "PermissionError en modo a")
    except OSError as error:
        print(f"[ERROR] No se pudo agregar el registro: {error}")
        registrar_evento("ERROR_ESCRITURA", f"OSError en modo a: {error}")


def procesar_y_buscar_contactos():
    print("\n--- PROCESAR Y CONSULTAR CONTACTOS ---")
    contactos, lineas_invalidas, estado = cargar_contactos_texto()
    if estado == "ERROR":
        return
    if estado == "NO_EXISTE" or not contactos:
        print("[AVISO] No hay registros validos para procesar. Registre contactos primero.")
        return

    while True:
        print("\n1. Buscar por ID exacto")
        print("2. Buscar por nombre o telefono")
        print("3. Mostrar conteo y estadisticas")
        print("0. Volver al menu principal")
        subopcion = limpiar_texto(input("Seleccione una opcion de consulta (0-3): "))

        if subopcion == "0":
            return

        if subopcion == "1":
            while True:
                entrada = limpiar_texto(input("Ingrese el ID a buscar ('0' para cancelar): "))
                if entrada == "0":
                    break
                id_buscado = validar_id(entrada)
                if id_buscado is None:
                    print("[ERROR] ID invalido. Ingrese un numero entero positivo.")
                    continue
                resultado = [c for c in contactos if c["id"] == id_buscado]
                if resultado:
                    print("\nCoincidencia encontrada:")
                    imprimir_tabla_contactos(resultado)
                else:
                    print(f"[AVISO] No existe ningun contacto con ID {id_buscado}.")
                registrar_evento("BUSQUEDA_ID", f"ID={id_buscado}, coincidencias={len(resultado)}")
                break

        elif subopcion == "2":
            while True:
                termino = limpiar_texto(input("Texto o digitos a buscar ('0' para cancelar): "))
                if termino == "0":
                    break
                if not termino:
                    print("[ERROR] El termino de busqueda no puede estar vacio.")
                    continue
                termino_lower = termino.lower()
                resultados = [
                    c for c in contactos
                    if termino_lower in c["nombre"].lower() or termino_lower in c["telefono"]
                ]
                if resultados:
                    porcentaje = (len(resultados) * 100) / len(contactos)
                    print(f"\nCoincidencias encontradas ({len(resultados)} de {len(contactos)} | {porcentaje:.1f}%):")
                    imprimir_tabla_contactos(resultados)
                else:
                    print(f"[AVISO] Sin coincidencias para '{termino}'.")
                registrar_evento("BUSQUEDA_TEXTO", f"termino='{termino}', coincidencias={len(resultados)}")
                break

        elif subopcion == "3":
            ids = [c["id"] for c in contactos]
            promedio_largo = sum(len(c["nombre"]) for c in contactos) / len(contactos)
            tamano_txt = os.path.getsize(RUTA_TEXTO)
            tamano_bin = os.path.getsize(RUTA_BINARIO) if os.path.isfile(RUTA_BINARIO) else None

            print("\n--- ESTADISTICAS DEL ARCHIVO DE CONTACTOS ---")
            print(f"Total de contactos validos:      {len(contactos)}")
            print(f"Lineas omitidas por formato:     {lineas_invalidas}")
            print(f"ID minimo / ID maximo:           {min(ids)} / {max(ids)}")
            print(f"Longitud promedio de nombres:    {promedio_largo:.1f} caracteres")
            print(f"Tamano contactos.txt (UTF-8):    {tamano_txt} bytes")
            if tamano_bin is not None:
                print(f"Tamano contactos.bin (binario):  {tamano_bin} bytes")
            else:
                print("Tamano contactos.bin (binario):  Aun no generado")
            registrar_evento("ESTADISTICAS", f"total={len(contactos)}, bytes_txt={tamano_txt}")

        else:
            print("[ERROR] Opcion invalida. Ingrese un numero del 0 al 3.")


def guardar_respaldo_binario():
    print("\n--- SERIALIZAR CONTACTOS EN ARCHIVO BINARIO (MODO 'wb') ---")
    contactos, _, estado = cargar_contactos_texto()
    if estado == "ERROR":
        return
    if estado == "NO_EXISTE" or not contactos:
        print("[AVISO] No hay contactos validos en contactos.txt para serializar.")
        return

    try:
        with open(RUTA_BINARIO, "wb") as archivo:
            archivo.write(FIRMA_BINARIA)
            for contacto in contactos:
                nombre_bytes = contacto["nombre"].encode("utf-8")
                telefono_bytes = contacto["telefono"].encode("ascii")
                bloque = FORMATO_REGISTRO.pack(contacto["id"], nombre_bytes, telefono_bytes)
                archivo.write(bloque)

        tamano_esperado = TAMANO_CABECERA + len(contactos) * TAMANO_REGISTRO
        tamano_real = os.path.getsize(RUTA_BINARIO)
        if tamano_real != tamano_esperado:
            print("[ERROR] Inconsistencia de tamano al verificar contactos.bin.")
            return

        registrar_evento("BINARIO_WB", f"{len(contactos)} registros, {tamano_real} bytes")
        print(f"[EXITO] Respaldo binario generado en: {RUTA_BINARIO}")
        print(f"Firma de cabecera:       {FIRMA_BINARIA.decode('ascii')} ({TAMANO_CABECERA} bytes)")
        print(f"Esquema por registro:    <I30s10s ({TAMANO_REGISTRO} bytes fijos)")
        print(f"Registros serializados:  {len(contactos)}")
        print(f"Tamano total verificado: {tamano_real} bytes")
    except PermissionError:
        print("[ERROR] Permiso denegado al escribir contactos.bin.")
        registrar_evento("ERROR_BINARIO", "PermissionError en wb")
    except (OSError, struct.error, UnicodeEncodeError) as error:
        print(f"[ERROR] No se pudo generar contactos.bin: {error}")
        registrar_evento("ERROR_BINARIO", f"Fallo wb: {error}")


def leer_binario_y_cursor():
    print("\n--- RECUPERAR ARCHIVO BINARIO Y ACCESO POR CURSOR (seek / tell) ---")
    if not os.path.isfile(RUTA_BINARIO):
        print("[AVISO] El archivo contactos.bin aun no existe. Genere el respaldo con la opcion 5.")
        return

    try:
        with open(RUTA_BINARIO, "rb") as archivo:
            firma = archivo.read(TAMANO_CABECERA)
            if firma != FIRMA_BINARIA:
                print("[ERROR] Archivo binario invalido: la cabecera no coincide con 'CNTC'.")
                registrar_evento("ERROR_BINARIO", "Firma invalida en contactos.bin")
                return

            archivo.seek(0, 2)
            tamano_total = archivo.tell()
            cuerpo = tamano_total - TAMANO_CABECERA
            if cuerpo < 0 or cuerpo % TAMANO_REGISTRO != 0:
                print("[ERROR] Archivo binario corrupto: tamano incompatible con el esquema de 44 bytes.")
                registrar_evento("ERROR_BINARIO", f"Tamano invalido: {tamano_total} bytes")
                return

            total_registros = cuerpo // TAMANO_REGISTRO
            if total_registros == 0:
                print("[AVISO] El archivo binario no contiene registros.")
                return

            archivo.seek(TAMANO_CABECERA)
            encabezado = f"{'Pos':<4} | {'Offset':<8} | {'ID':<8} | {'Nombre':<28} | {'Telefono':<10}"
            print(encabezado)
            print("-" * len(encabezado))

            for posicion in range(1, total_registros + 1):
                offset_actual = archivo.tell()
                bloque = archivo.read(TAMANO_REGISTRO)
                id_c, nombre_b, tel_b = FORMATO_REGISTRO.unpack(bloque)
                nombre = nombre_b.rstrip(b"\x00").decode("utf-8")
                telefono = tel_b.rstrip(b"\x00").decode("ascii")
                print(f"{posicion:<4} | {offset_actual:<8} | {id_c:<8} | {nombre:<28} | {telefono:<10}")

            print(f"\nFirma verificada: {firma.decode('ascii')} | Total: {total_registros} registro(s) | {tamano_total} bytes")
            registrar_evento("BINARIO_RB", f"{total_registros} registros recuperados")

            while True:
                entrada = limpiar_texto(
                    input(f"\nConsultar registro directo por posicion con seek() (1-{total_registros}, '0' volver): ")
                )
                if entrada == "0":
                    return
                pos_elegida = validar_entero_rango(entrada, 1, total_registros)
                if pos_elegida is None:
                    print(f"[ERROR] Ingrese un numero entre 1 y {total_registros}, o '0' para volver.")
                    continue

                offset_destino = TAMANO_CABECERA + (pos_elegida - 1) * TAMANO_REGISTRO
                archivo.seek(offset_destino)
                posicion_cursor = archivo.tell()
                bloque = archivo.read(TAMANO_REGISTRO)
                id_c, nombre_b, tel_b = FORMATO_REGISTRO.unpack(bloque)
                nombre = nombre_b.rstrip(b"\x00").decode("utf-8")
                telefono = tel_b.rstrip(b"\x00").decode("ascii")

                print(f"\n[CURSOR] seek({offset_destino}) -> tell() = {posicion_cursor} bytes")
                print(f"Registro #{pos_elegida}: ID={id_c} | Nombre={nombre} | Telefono={telefono}")
                registrar_evento("CURSOR_SEEK", f"pos={pos_elegida}, offset={posicion_cursor}, ID={id_c}")
    except PermissionError:
        print("[ERROR] Permiso denegado al leer contactos.bin.")
    except (OSError, struct.error, UnicodeDecodeError) as error:
        print(f"[ERROR] No se pudo decodificar contactos.bin: {error}")
        registrar_evento("ERROR_BINARIO", f"Fallo decodificacion: {error}")


def ver_historial_operaciones():
    print("\n--- HISTORIAL DE OPERACIONES (operaciones.log) ---")
    if not os.path.isfile(RUTA_LOG):
        print("[AVISO] Aun no se han registrado eventos en el historial.")
        return
    try:
        with open(RUTA_LOG, "r", encoding="utf-8") as archivo:
            lineas = [linea.strip() for linea in archivo if linea.strip()]
        if not lineas:
            print("[AVISO] El archivo de historial esta vacio.")
            return
        for linea in lineas:
            print(linea)
        print(f"\nTotal de eventos registrados: {len(lineas)}")
    except OSError as error:
        print(f"[ERROR] No se pudo leer el historial: {error}")


def mostrar_menu():
    print("\n" + "=" * 64)
    print("    SISTEMA DE GESTION DE CONTACTOS - PERSISTENCIA DE DATOS")
    print("=" * 64)
    print("1. Crear / sobrescribir archivo de texto (modo 'w')")
    print("2. Leer y mostrar contactos linea por linea (modo 'r')")
    print("3. Agregar nuevo contacto sin sobrescribir (modo 'a')")
    print("4. Procesar datos: buscar y contabilizar contactos")
    print("5. Serializar respaldo binario estructurado (modo 'wb')")
    print("6. Recuperar binario y consultar por cursor (seek / tell)")
    print("7. Ver historial persistente de operaciones (.log)")
    print("8. Salir del programa")
    print("-" * 64)


def ejecutar_sistema():
    try:
        while True:
            mostrar_menu()
            opcion = limpiar_texto(input("Seleccione una opcion (1-8): "))

            if opcion == "1":
                crear_archivo_texto()
            elif opcion == "2":
                leer_archivo_linea_por_linea()
            elif opcion == "3":
                agregar_contacto_sin_sobrescribir()
            elif opcion == "4":
                procesar_y_buscar_contactos()
            elif opcion == "5":
                guardar_respaldo_binario()
            elif opcion == "6":
                leer_binario_y_cursor()
            elif opcion == "7":
                ver_historial_operaciones()
            elif opcion == "8":
                registrar_evento("CIERRE", "Salida ordenada del sistema")
                print("\n[EXITO] Todos los recursos fueron liberados. Saliendo del sistema...")
                break
            else:
                print("[ERROR] Opcion invalida. Ingrese un numero del 1 al 8.")
    except (KeyboardInterrupt, EOFError):
        registrar_evento("INTERRUPCION", "Cierre por interrupcion de teclado")
        print("\n[AVISO] Ejecucion interrumpida de forma segura. Cerrando sistema...")


if __name__ == "__main__":
    ejecutar_sistema()