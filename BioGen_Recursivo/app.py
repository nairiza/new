from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


def crear_estado_inicial():
    """Inicializa las 6 muestras de ADN y sus estados de consumo paralelos."""
    return {
        "secuencias": ["ACGCA", "ATGCA", "CTATC", "ATA", "GCTATCG", "CGTTAG"],
        "consumidas": [False, False, True, False, False, False],
        "resultado": None,
    }


estado = crear_estado_inicial()


# 1. BUSQUEDA LINEAL RECURSIVA: localiza la muestra sin distinguir mayusculas
def buscar_secuencia(secuencias, buscada, indice=0):
    if indice >= len(secuencias):
        return -1
    if secuencias[indice].lower() == buscada.lower():
        return indice
    return buscar_secuencia(secuencias, buscada, indice + 1)


# 2. RECURSIVIDAD EN CADENAS: verifica si la cadena de ADN es palindromica
def es_palindromica(cadena, izquierda, derecha):
    if izquierda >= derecha:
        return True
    if cadena[izquierda].lower() != cadena[derecha].lower():
        return False
    return es_palindromica(cadena, izquierda + 1, derecha - 1)


# 3. RECURSIVIDAD EN ARREGLOS: cuenta cuantas muestras validas siguen disponibles
def contar_validas_disponibles(secuencias, consumidas, indice=0):
    if indice >= len(secuencias):
        return 0

    apta = 0
    muestra = secuencias[indice]
    if (
        not consumidas[indice]
        and len(muestra) >= 5
        and es_palindromica(muestra, 0, len(muestra) - 1)
    ):
        apta = 1

    return apta + contar_validas_disponibles(secuencias, consumidas, indice + 1)


@app.route("/", methods=["GET", "POST"])
def inicio():
    secuencias = estado["secuencias"]
    consumidas = estado["consumidas"]

    if request.method == "POST":
        solicitada = request.form.get("secuencia", "").strip()

        if not solicitada:
            estado["resultado"] = {
                "autorizado": False,
                "muestra": "(vacio)",
                "posicion": -1,
                "titulo": "ANALISIS RECHAZADO",
                "detalle": "Debes ingresar una secuencia de ADN para evaluar.",
            }
            return redirect(url_for("inicio"))

        posicion = buscar_secuencia(secuencias, solicitada, 0)

        if posicion == -1:
            estado["resultado"] = {
                "autorizado": False,
                "muestra": solicitada.upper(),
                "posicion": -1,
                "titulo": "ANALISIS RECHAZADO",
                "detalle": "Secuencia no registrada en el catalogo de BioGen Lab.",
            }
        elif consumidas[posicion]:
            estado["resultado"] = {
                "autorizado": False,
                "muestra": secuencias[posicion],
                "posicion": posicion,
                "titulo": "ANALISIS RECHAZADO",
                "detalle": "Esta muestra ya fue consumida en un proceso anterior.",
            }
        elif len(secuencias[posicion]) < 5:
            estado["resultado"] = {
                "autorizado": False,
                "muestra": secuencias[posicion],
                "posicion": posicion,
                "titulo": "ANALISIS RECHAZADO",
                "detalle": "Secuencia demasiado corta (la enzima exige al menos 5 bases).",
            }
        elif not es_palindromica(secuencias[posicion], 0, len(secuencias[posicion]) - 1):
            estado["resultado"] = {
                "autorizado": False,
                "muestra": secuencias[posicion],
                "posicion": posicion,
                "titulo": "ANALISIS RECHAZADO",
                "detalle": "Secuencia no palindromica (no coincide desde ambos extremos).",
            }
        else:
            consumidas[posicion] = True
            estado["resultado"] = {
                "autorizado": True,
                "muestra": secuencias[posicion],
                "posicion": posicion,
                "titulo": "ENZIMA ACTIVADA",
                "detalle": "Secuencia palindromica valida. La muestra fue procesada y marcada como consumida.",
            }

        return redirect(url_for("inicio"))

    restantes = contar_validas_disponibles(secuencias, consumidas, 0)
    registros = []
    for i in range(len(secuencias)):
        registros.append(
            {
                "indice": i,
                "secuencia": secuencias[i],
                "longitud": len(secuencias[i]),
                "consumida": consumidas[i],
            }
        )

    return render_template(
        "index.html",
        registros=registros,
        restantes=restantes,
        resultado=estado["resultado"],
    )


@app.route("/reiniciar", methods=["POST"])
def reiniciar():
    nuevo = crear_estado_inicial()
    estado["secuencias"] = nuevo["secuencias"]
    estado["consumidas"] = nuevo["consumidas"]
    estado["resultado"] = None
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)