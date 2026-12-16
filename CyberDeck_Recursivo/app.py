from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


def crear_arbol_inicial():
    """Retorna el diccionario limpio del arbol de habilidades Netrunner."""
    return {
        0: {
            "nombre": "Enlace Neuronal Base",
            "rama": "Raiz",
            "req": [],
            "costo": 0,
            "desbloqueada": True,
        },
        # Rama 1: Infiltracion
        1: {
            "nombre": "Escaneo de Puertos",
            "rama": "Infiltracion",
            "req": [0],
            "costo": 500,
            "desbloqueada": False,
        },
        2: {
            "nombre": "Rompe-Firewalls v2",
            "rama": "Infiltracion",
            "req": [1],
            "costo": 1000,
            "desbloqueada": False,
        },
        3: {
            "nombre": "Modo Fantasma Total",
            "rama": "Infiltracion",
            "req": [2],
            "costo": 1800,
            "desbloqueada": False,
        },
        # Rama 2: Sobrecarga
        4: {
            "nombre": "Cortocircuito Rapido",
            "rama": "Sobrecarga",
            "req": [0],
            "costo": 500,
            "desbloqueada": False,
        },
        5: {
            "nombre": "Virus de Sinapsis",
            "rama": "Sobrecarga",
            "req": [4],
            "costo": 1200,
            "desbloqueada": False,
        },
        6: {
            "nombre": "Apagon de Sector",
            "rama": "Sobrecarga",
            "req": [5],
            "costo": 2000,
            "desbloqueada": False,
        },
        # Nodo Hibrido (requiere el ID 2 y el ID 5 a la vez)
        7: {
            "nombre": "Protocolo Cero Absoluto",
            "rama": "Hibrida: Infiltracion + Sobrecarga",
            "req": [2, 5],
            "costo": 2500,
            "desbloqueada": False,
        },
    }

estado = {
    "bits": 2000,
    "arbol": crear_arbol_inicial(),
    "traza": [
        "Sistema CyberDeck inicializado. Ingresa un ID para iniciar el rastreo recursivo."
    ],
    "mensaje": "",
    "tipo_mensaje": "info",
}


def resolver_requisitos_recursivo(id_nodo, plan_ordenado, en_plan, traza, nivel=0):
    """
    Recorre recursivamente el arbol desde la habilidad objetivo hasta los
    nodos ya desbloqueados (casos base), guardando la traza de llamadas.
    """
    sangria = "   " * nivel
    arbol = estado["arbol"]

    if id_nodo not in arbol:
        traza.append(f"{sangria}[ERROR] El ID {id_nodo} no existe en el CyberDeck.")
        return False

    nodo = arbol[id_nodo]

    if nodo["desbloqueada"]:
        traza.append(
            f"{sangria}[CASO BASE] ID {id_nodo} ({nodo['nombre']}) ya esta desbloqueada. Se detiene esta rama."
        )
        return True

    if id_nodo in en_plan:
        traza.append(
            f"{sangria}[CASO BASE] ID {id_nodo} ({nodo['nombre']}) ya fue incluida en la ruta."
        )
        return True

    traza.append(
        f"{sangria}[DESCENSO] Evaluando ID {id_nodo} ({nodo['nombre']}) -> Requiere: {nodo['req']}"
    )

    for req_id in nodo["req"]:
        ok = resolver_requisitos_recursivo(
            req_id, plan_ordenado, en_plan, traza, nivel + 1
        )
        if not ok:
            return False

    en_plan.add(id_nodo)
    plan_ordenado.append(id_nodo)
    traza.append(
        f"{sangria}[RETORNO] Listo para instalar ID {id_nodo} ({nodo['nombre']}) | Costo: {nodo['costo']} Bits."
    )
    return True


@app.route("/", methods=["GET"])
def inicio():
    return render_template(
        "index.html",
        arbol=estado["arbol"],
        bits=estado["bits"],
        traza=estado["traza"],
        mensaje=estado["mensaje"],
        tipo_mensaje=estado["tipo_mensaje"],
    )


@app.route("/desbloquear", methods=["POST"])
def desbloquear():
    texto_id = request.form.get("habilidad_id", "").strip()
    estado["traza"] = []

    try:
        objetivo_id = int(texto_id)
    except ValueError:
        estado["mensaje"] = "Debes ingresar un numero entero valido."
        estado["tipo_mensaje"] = "error"
        estado["traza"] = ["[ERROR] Entrada no numerica rechazada."]
        return redirect(url_for("inicio"))

    if objetivo_id not in estado["arbol"]:
        estado["mensaje"] = f"El ID {objetivo_id} no existe en el arbol."
        estado["tipo_mensaje"] = "error"
        estado["traza"] = [f"[ERROR] El ID {objetivo_id} esta fuera de rango (0 a 7)."]
        return redirect(url_for("inicio"))

    if estado["arbol"][objetivo_id]["desbloqueada"]:
        nombre = estado["arbol"][objetivo_id]["nombre"]
        estado["traza"] = [
            f"[CASO BASE] ID {objetivo_id} ({nombre}) ya estaba desbloqueada. No se realizan llamadas recursivas."
        ]
        estado["mensaje"] = f"La habilidad '{nombre}' ya se encontraba desbloqueada."
        estado["tipo_mensaje"] = "info"
        return redirect(url_for("inicio"))

    plan_ordenado = []
    en_plan = set()

    exito = resolver_requisitos_recursivo(
        objetivo_id, plan_ordenado, en_plan, estado["traza"]
    )

    if not exito:
        estado["mensaje"] = "No se pudo completar la validacion recursiva."
        estado["tipo_mensaje"] = "error"
        return redirect(url_for("inicio"))

    costo_total = sum(estado["arbol"][hid]["costo"] for hid in plan_ordenado)

    if estado["bits"] < costo_total:
        estado["traza"].append(
            f"[RECHAZADO] Costo total de la cadena: {costo_total} Bits | Disponible: {estado['bits']} Bits. Sin desbloqueos parciales."
        )
        estado["mensaje"] = (
            f"Bits insuficientes: necesitas {costo_total} Bits y tienes {estado['bits']} Bits. Operacion rechazada."
        )
        estado["tipo_mensaje"] = "error"
        return redirect(url_for("inicio"))

    estado["bits"] -= costo_total
    nombres_desbloqueados = []
    for hid in plan_ordenado:
        estado["arbol"][hid]["desbloqueada"] = True
        nombres_desbloqueados.append(f"[{hid}] {estado['arbol'][hid]['nombre']}")

    estado["traza"].append(
        f"[COMPLETADO] Desbloqueadas en orden: {' -> '.join(nombres_desbloqueados)} | Gastado: {costo_total} Bits | Restante: {estado['bits']} Bits."
    )
    estado["mensaje"] = (
        f"Desbloqueo exitoso ({len(plan_ordenado)} habilidades). Gastaste {costo_total} Bits."
    )
    estado["tipo_mensaje"] = "exito"
    return redirect(url_for("inicio"))


@app.route("/ganar_bits", methods=["POST"])
def ganar_bits():
    estado["bits"] += 2000
    estado["mensaje"] = "Recibiste +2000 Bits de energia en tu CyberDeck."
    estado["tipo_mensaje"] = "info"
    estado["traza"].append(f"[RECURSO] +2000 Bits agregados. Saldo actual: {estado['bits']} Bits.")
    return redirect(url_for("inicio"))


@app.route("/reiniciar", methods=["POST"])
def reiniciar():
    estado["bits"] = 2000
    estado["arbol"] = crear_arbol_inicial()
    estado["traza"] = ["[SISTEMA] Arbol reiniciado a su configuracion inicial (2000 Bits)."]
    estado["mensaje"] = "Arbol de habilidades reiniciado correctamente."
    estado["tipo_mensaje"] = "info"
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)