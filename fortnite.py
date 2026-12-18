jugadores = ["Nova", "Rift", "Blaze", "Echo", "Vortex"]
eliminaciones = [6, 8, 4, 8, 5]
asistencias = [3, 1, 5, 2, 4]
posiciones = [7, 3, 12, 5, 9]
danios = [1420, 1780, 1210, 1690, 1380]

cantidad = len(jugadores)
datos_validos = (
    len(eliminaciones) == cantidad
    and len(asistencias) == cantidad
    and len(posiciones) == cantidad
    and len(danios) == cantidad
)

if not datos_validos:
    print("ERROR: los arreglos del reporte están desincronizados.")
else:
    clasificacion = []
    for i in range(cantidad):
        jugador = {
            "alias": jugadores[i],
            "eliminaciones": eliminaciones[i],
            "asistencias": asistencias[i],
            "posicion": posiciones[i],
            "danio": danios[i],
            "puntos": 0
        }
        clasificacion.append(jugador)

    for jugador in clasificacion:
        puntos = (jugador["eliminaciones"] * 100) + (jugador["asistencias"] * 40)
        
        if jugador["posicion"] <= 3:
            puntos += 500
        elif jugador["posicion"] <= 10:
            puntos += 300
        else:
            puntos += 100
            
        jugador["puntos"] = puntos

    for i in range(len(clasificacion) - 1):
        for j in range(len(clasificacion) - 1 - i):
            if clasificacion[j]["puntos"] < clasificacion[j + 1]["puntos"]:
                auxiliar = clasificacion[j]
                clasificacion[j] = clasificacion[j + 1]
                clasificacion[j + 1] = auxiliar

    print("=== CLASIFICACIÓN DEL ESCUADRÓN ===")
    for i in range(len(clasificacion)):
        jugador = clasificacion[i]
        print(
            i + 1,
            "-",
            jugador["alias"],
            "| Eliminaciones:",
            jugador["eliminaciones"],
            "| Asistencias:",
            jugador["asistencias"],
            "| Posición:",
            jugador["posicion"],
            "| Daño:",
            jugador["danio"],
            "| Puntos:",
            jugador["puntos"]
        )

    print(f"\nMVP DE LA PARTIDA: {clasificacion[0]['alias']} con {clasificacion[0]['puntos']} puntos.\n")

    busqueda = input("Ingresa el alias a buscar: ").lower()
    encontrado = False
    
    for i in range(len(clasificacion)):
        if clasificacion[i]["alias"].lower() == busqueda:
            print(f"\nJugador encontrado:")
            print(f"Alias: {clasificacion[i]['alias']}")
            print(f"Posición en ranking: #{i+1}")
            print(f"Puntos: {clasificacion[i]['puntos']}")
            print(f"Eliminaciones: {clasificacion[i]['eliminaciones']}")
            print(f"Asistencias: {clasificacion[i]['asistencias']}")
            print(f"Posición final: {clasificacion[i]['posicion']}")
            print(f"Daño: {clasificacion[i]['danio']}")
            encontrado = True
            break
            
    if not encontrado:
        print("Jugador no encontrado.")