from flask import Flask, render_template, request

app = Flask(__name__)

SALAS = [
    "Camara de Espejos",
    "Pasillo Laser",
    "Reloj de Engranajes",
    "Panel Maestro",
]


# 1. SUMATORIA RECURSIVA: acumula los minutos empleados en las 4 salas
def sumar_tiempos(tiempos, indice=0):
    if indice == len(tiempos):
        return 0
    return tiempos[indice] + sumar_tiempos(tiempos, indice + 1)


# 2. CONTEO RECURSIVO: cuenta cuantas salas se resolvieron dentro de la meta rapida
def contar_pistas_bonus(tiempos, meta_rapida, indice=0):
    if indice == len(tiempos):
        return 0
    pista = 1 if tiempos[indice] <= meta_rapida else 0
    return pista + contar_pistas_bonus(tiempos, meta_rapida, indice + 1)


# 3. POTENCIA RECURSIVA: calcula claves posibles del panel (2 estados ^ interruptores)
def calcular_potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * calcular_potencia(base, exponente - 1)


# 4. FACTORIAL RECURSIVO: calcula ordenes posibles para insertar las llaves maestras
def calcular_factorial(n):
    if n <= 1:
        return 1
    return n * calcular_factorial(n - 1)


@app.route("/", methods=["GET", "POST"])
def inicio():
    valores = {
        "tiempo_limite": "60",
        "sala_1": "12",
        "sala_2": "15",
        "sala_3": "10",
        "sala_4": "14",
        "meta_rapida": "15",
        "interruptores": "4",
        "llaves": "4",
    }
    error = None
    resultados = None

    if request.method == "POST":
        for clave in valores:
            valores[clave] = request.form.get(clave, "").strip()

        try:
            tiempo_limite = int(valores["tiempo_limite"])
            tiempos = [
                int(valores["sala_1"]),
                int(valores["sala_2"]),
                int(valores["sala_3"]),
                int(valores["sala_4"]),
            ]
            meta_rapida = int(valores["meta_rapida"])
            interruptores = int(valores["interruptores"])
            llaves = int(valores["llaves"])
        except ValueError:
            error = "Todos los campos deben contener numeros enteros validos."
            return render_template(
                "index.html",
                salas=SALAS,
                valores=valores,
                error=error,
                resultados=None,
            )

        if not (1 <= tiempo_limite <= 180):
            error = "El tiempo limite debe estar entre 1 y 180 minutos."
        elif any(t <= 0 or t > 60 for t in tiempos):
            error = "El tiempo de cada sala debe estar entre 1 y 60 minutos."
        elif not (1 <= meta_rapida <= 60):
            error = "La meta rapida debe estar entre 1 y 60 minutos."
        elif not (1 <= interruptores <= 10):
            error = "Los interruptores deben estar entre 1 y 10."
        elif not (1 <= llaves <= 12):
            error = "Las llaves maestras deben estar entre 1 y 12."
        else:
            tiempo_total = sumar_tiempos(tiempos)
            pistas_bonus = contar_pistas_bonus(tiempos, meta_rapida)
            claves_panel = calcular_potencia(2, interruptores)
            ordenes_llaves = calcular_factorial(llaves)

            diferencia = tiempo_limite - tiempo_total

            resultados = {
                "exito": diferencia >= 0,
                "tiempo_limite": tiempo_limite,
                "tiempo_total": tiempo_total,
                "diferencia": abs(diferencia),
                "meta_rapida": meta_rapida,
                "pistas_bonus": pistas_bonus,
                "interruptores": interruptores,
                "claves_panel": claves_panel,
                "llaves": llaves,
                "ordenes_llaves": ordenes_llaves,
            }

    return render_template(
        "index.html",
        salas=SALAS,
        valores=valores,
        error=error,
        resultados=resultados,
    )


if __name__ == "__main__":
    app.run(debug=True)