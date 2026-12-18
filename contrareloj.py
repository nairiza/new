tiempos = [96.42, 94.87, 95.31, 93.95, 97.10, 94.28, 95.02, 93.71]

print("MARIO KART WORLD - CONTRARRELOJ")
print("Tiempos registrados:")
for tiempo in tiempos:
    print(f"{tiempo:.2f}", end=" ")
print()

for i in range(1, len(tiempos)):
    tiempo_actual = tiempos[i]
    j = i - 1
    while j >= 0 and tiempos[j] > tiempo_actual:
        tiempos[j + 1] = tiempos[j]
        j -= 1
    tiempos[j + 1] = tiempo_actual

print("\nClasificación final:")
for tiempo in tiempos:
    print(f"{tiempo:.2f}", end=" ")

mejor_tiempo = tiempos[0]
peor_tiempo = tiempos[len(tiempos) - 1]
diferencia = peor_tiempo - mejor_tiempo

clasificados = 0
for tiempo in tiempos:
    if tiempo <= 95.00:
        clasificados += 1

print(f"\n\nMejor tiempo: {mejor_tiempo:.2f} s")
print(f"Peor tiempo: {peor_tiempo:.2f} s")
print(f"Diferencia: {diferencia:.2f} s")
print(f"Clasificados: {clasificados}")

if clasificados >= 4:
    print("Resultado: Se completa el mínimo de clasificados.")
else:
    print("Resultado: No se completa el mínimo de clasificados.")