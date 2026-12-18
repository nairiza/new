import os #esta libreris es para trabajar con archivos y directorios
import base64 #y esta libreria es para trabajar con codificacion base64, la base 64 es un sistema 
#de codificacion que permite representar datos binarios en formato de texto, utilizando 64 
#caracteres diferentes. Esto es útil para transmitir datos binarios a traves de medios que solo
#soportan texto, como el correo electronico o ciertos protocolos de red.

LOGO_FESTIVAL = ( #los bytes es el peso de la imagen en bytes, y se codifica en base64 para poder guardarla en un archivo de texto
    "iVBORw0KGgoAAAANSUhEUgAAABgAAAACYAIAAABvFaqvAAAA40LEQVR42mP8900X"
    "AzUAEwOVAAsaX0jek0id7x5ux2mQkLwnn44HkQYJyxSim8VEnikMDAx80h7Izmf"
    "Bpe5Ry1JcUnI10TQmbCaCzhEEIYIg/I4l4CKBAOFvT7czMDB8e7od2SzSDIkbAg"
    "H4zSI/jD5d2YE9+t893P7pyg488UJ+rH3Y8JZLGpFSuKQ9P2x4S6bX4GbhnWvF"
    "gkQ2i665n4mkEMUjzohWsEHyITz3oiViuClocY/FIMySAG4lWHLNwGoRpfSQUSELD"
    "NAWfQZjexOoQogxCdhp+U4gyCLNUJd8gYgAam9J7DUthD4YAAAAASUVORK5CYII="
) #los bytes sirven como una representacion compacta de datos binarios, 
#en este caso, la imagen del logo del festival.

try:
    if not os.path.isfile("festival.txt"): #manejo de excepciones
                                           #isfile sirve para verificar si un archivo existe
                                           #y es un archivo regular (no un directorio ni un enlace simbólico).
        nombre = input("Nombre de tu festival: ").strip()
        if not nombre:
            raise ValueError("El festival necesita un nombre.") 
        
        with open("festival.txt", "w", encoding="utf-8") as archivo: #"w" = Write, "utf-8" = codificacion de caracteres
            archivo.write(f"{nombre}\n500\n") 
        print(f"¡Bienvenido al {nombre}! Presupuesto inicial: 500 mil dólares.")
        
        if not os.path.isfile("logo_festival.png"):
            with open("logo_festival.png", "wb") as archivo: # "wb" = Write Binary
                archivo.write(base64.b64decode(LOGO_FESTIVAL))
            print("Logo del festival creado.")

    with open("logo_festival.png", "rb") as archivo: # "rb" = Read Binary
        imagen = archivo.read()
        if not imagen.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("El logo no tiene una firma PNG válida.")
        print(f"Logo verificado: {len(imagen)} bytes.")

    with open("festival.txt", "r", encoding="utf-8") as archivo: #enconding 
        lineas = archivo.read().splitlines()
    
    nombre_festival = lineas[0]
    presupuesto = int(lineas[1])
    artistas = [linea.split("|") for linea in lineas[2:]] # : es extraccion
    
    saldo = presupuesto - sum(int(art[2]) for art in artistas)
    print(f"\nSaldo disponible: {saldo} mil dólares.")

    print("\n--- CONTRATAR NUEVO ARTISTA ---")
    nombre_artista = input("Nombre de la banda/artista: ").strip()
    genero = input("Género (ROCK/POP/INDIE/ELECTRO): ").strip().upper()
    
    try:
        costo = int(input("Costo de contratación (en miles): "))
    except ValueError:
        raise ValueError("El costo debe ser un número entero.")

    if (not nombre_artista or "|" in nombre_artista or genero not in ("ROCK", "POP", "INDIE", "ELECTRO") or costo <= 0):
        print("Datos del artista inválidos.")
    elif any(nombre_artista.casefold() == art[0].casefold() for art in artistas):
        print("Esta banda ya está contratada en el festival.")
    elif costo > saldo:
        print("Presupuesto insuficiente. ¡El festival quebraría!")
    else:
        #"a" - Append)
        with open("festival.txt", "a", encoding="utf-8") as archivo: 
            archivo.write(f"{nombre_artista}|{genero}|{costo}\n")
        print(f"¡{nombre_artista} ha sido añadido al cartel!")

    with open("festival.txt", "r", encoding="utf-8") as archivo: 
        lineas = archivo.read().splitlines()
    
    print(f"\n--- CARTEL OFICIAL DEL {lineas[0]} ---")
    saldo_final = int(lineas[1])
    for linea in lineas[2:]:
        nombre, gen, precio = linea.split("|")
        saldo_final -= int(precio)
        print(f"🎵 {nombre} | Género: {gen} | Costo: {precio} mil")
    print(f"\nSaldo restante: {saldo_final} mil dólares.")

except FileNotFoundError:
    print("Error: No se encontró el archivo del festival.")
except PermissionError:
    print("Error: No tienes permisos para acceder a estos archivos.")
except UnicodeError:
    print("Error: El archivo no está codificado en UTF-8.")
except OSError as error:
    print(f"Error del sistema al acceder al archivo: {error}")
except ValueError as error:
    print(f"Error en los datos ingresados: {error}")
except IndexError:
    print("Error: El archivo está corrupto o le faltan datos en alguna línea.")