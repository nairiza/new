from collections import deque

episodios_guardados = [3, 4, 5, 6, 7]
episodios_guardados.append(8)
episodios_guardados.append(9)

cola_pendientes = deque(episodios_guardados)
historial = []

cantidad_a_ver = int(input("Cuantos capitulos veras hoy? "))

if 1 <= cantidad_a_ver <= len(cola_pendientes):

    for _ in range(cantidad_a_ver):
        episodio = cola_pendientes.popleft()
        historial.append(episodio)

    print("Episodios guardados:", episodios_guardados)
    print("Episodios vistos en la sesion:", cantidad_a_ver)
    print("Ultimo episodio visto:", historial[-1])
 
    if cola_pendientes:
        print("Siguiente episodio pendiente:", cola_pendientes[0])
        print("Cola restante:", list(cola_pendientes))
    else:
        print("No quedan episodios pendientes.")

else:
    print("Cantidad no valida para la sesion.")

