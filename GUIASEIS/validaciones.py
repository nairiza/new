from datetime import datetime
import unicodedata

MAX_LONGITUD_ENTRADA = 200
LETRAS_MAYUS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETRAS_ASCII = LETRAS_MAYUS + "abcdefghijklmnopqrstuvwxyz"
CARACTERES_CODIGO = LETRAS_MAYUS + "0123456789-"
CARACTERES_NOMBRE_EQUIPO = LETRAS_ASCII + "0123456789 -/+."


def limpiar_texto(texto):
    if not isinstance(texto, str) or len(texto) > MAX_LONGITUD_ENTRADA:
        return ""
    if any(ord(caracter) < 32 or ord(caracter) == 127 for caracter in texto):
        return ""
    return " ".join(texto.strip().split())


def quitar_tildes(texto):
    descompuesto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


def validar_opcion_menu(entrada, opciones_validas):
    limpia = limpiar_texto(entrada)
    if limpia.isascii() and limpia in opciones_validas:
        return limpia
    return None


def validar_codigo(codigo):
    limpio = limpiar_texto(codigo).upper()
    if not (3 <= len(limpio) <= 12) or not limpio.isascii():
        return None
    if limpio.startswith("-") or limpio.endswith("-") or "--" in limpio:
        return None
    if not all(caracter in CARACTERES_CODIGO for caracter in limpio):
        return None
    if not any(caracter in LETRAS_MAYUS for caracter in limpio):
        return None
    return limpio


def validar_nombre_equipo(nombre):
    limpio = quitar_tildes(limpiar_texto(nombre))
    if not (3 <= len(limpio) <= 22) or not limpio.isascii():
        return None
    if "--" in limpio:
        return None
    if not all(caracter in CARACTERES_NOMBRE_EQUIPO for caracter in limpio):
        return None
    if sum(1 for caracter in limpio if caracter in LETRAS_ASCII) < 2:
        return None
    return limpio


def validar_nombre_estudiante(nombre):
    limpio = quitar_tildes(limpiar_texto(nombre))
    if not (3 <= len(limpio) <= 20) or not limpio.isascii():
        return None
    if not all(caracter in LETRAS_ASCII or caracter == " " for caracter in limpio):
        return None
    if sum(1 for caracter in limpio if caracter in LETRAS_ASCII) < 2:
        return None
    return limpio.title()


def buscar_equipo_por_codigo(equipos, codigo):
    if not isinstance(equipos, list) or not isinstance(codigo, str):
        return None
    codigo_normalizado = limpiar_texto(codigo).upper()
    if not codigo_normalizado or not codigo_normalizado.isascii():
        return None
    for equipo in equipos:
        if isinstance(equipo, dict) and equipo.get("codigo") == codigo_normalizado:
            return equipo
    return None


def validar_categoria(categoria_ingresada, categorias_validas):
    if not isinstance(categoria_ingresada, str):
        return None
    entrada = quitar_tildes(limpiar_texto(categoria_ingresada)).lower()
    if not entrada or not entrada.isascii():
        return None
    for categoria in categorias_validas:
        if quitar_tildes(categoria).lower() == entrada:
            return categoria
    return None


def validar_y_formatear_fecha(fecha_texto):
    texto = limpiar_texto(fecha_texto)
    if len(texto) != 10 or not texto.isascii():
        return None
    if texto[2] != "/" or texto[5] != "/":
        return None
    if not (texto[:2].isdecimal() and texto[3:5].isdecimal() and texto[6:].isdecimal()):
        return None
    try:
        fecha_objeto = datetime.strptime(texto, "%d/%m/%Y")
    except ValueError:
        return None
    if not (2020 <= fecha_objeto.year <= 2100):
        return None
    return fecha_objeto.strftime("%d/%m/%Y")


def obtener_estado_texto(disponible):
    return "Disponible" if bool(disponible) else "No Disponible"