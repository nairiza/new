using System;
using System.Collections.Generic;

namespace fortnite
{
public class Jugador
    {
        public string Alias { get; set; }
        public int Eliminaciones { get; set; }
        public int Asistencias { get; set; }
        public int Posicion { get; set; }
        public int Danio { get; set; }
        public int Puntos { get; set; }
    }

    public class Program
    {
        static void Main()
        {
            string[] jugadores = { "Nova", "Rift", "Blaze", "Echo", "Vortex" };
            int[] eliminaciones = { 6, 8, 4, 8, 5 };
            int[] asistencias = { 3, 1, 5, 2, 4 };
            int[] posiciones = { 7, 3, 12, 5, 9 };
            int[] danios = { 1420, 1780, 1210, 1690, 1380 };

            int cantidad = jugadores.Length;
            bool datosValidos =
                eliminaciones.Length == cantidad &&
                asistencias.Length == cantidad &&
                posiciones.Length == cantidad &&
                danios.Length == cantidad;

            if (!datosValidos)
            {
                Console.WriteLine("ERROR: los arreglos del reporte están desincronizados.");
            }
            else
            {
                List<Jugador> clasificacion = new List<Jugador>();

                for (int i = 0; i < cantidad; i++)
                {
                    Jugador jugador = new Jugador
                    {
                        Alias = jugadores[i],
                        Eliminaciones = eliminaciones[i],
                        Asistencias = asistencias[i],
                        Posicion = posiciones[i],
                        Danio = danios[i]
                    };
                    clasificacion.Add(jugador);
                }

                foreach (Jugador jugador in clasificacion)
                {
                    int puntos = (jugador.Eliminaciones * 100) + (jugador.Asistencias * 40);

                    if (jugador.Posicion <= 3)
                        puntos += 500;
                    else if (jugador.Posicion <= 10)
                        puntos += 300;
                    else
                        puntos += 100;

                    jugador.Puntos = puntos;
                }

                for (int i = 0; i < clasificacion.Count - 1; i++)
                {
                    for (int j = 0; j < clasificacion.Count - 1 - i; j++)
                    {
                        if (clasificacion[j].Puntos < clasificacion[j + 1].Puntos)
                        {
                            Jugador auxiliar = clasificacion[j];
                            clasificacion[j] = clasificacion[j + 1];
                            clasificacion[j + 1] = auxiliar;
                        }
                    }
                }

                Console.WriteLine("=== CLASIFICACIÓN DEL ESCUADRÓN ===");
                for (int i = 0; i < clasificacion.Count; i++)
                {
                    Jugador jugador = clasificacion[i];
                    Console.WriteLine(
                        (i + 1) + " - " +
                        jugador.Alias +
                        " | Eliminaciones: " + jugador.Eliminaciones +
                        " | Asistencias: " + jugador.Asistencias +
                        " | Posición: " + jugador.Posicion +
                        " | Daño: " + jugador.Danio +
                        " | Puntos: " + jugador.Puntos
                    );
                }

                Console.WriteLine("\nMVP DE LA PARTIDA: " + clasificacion[0].Alias + " con " + clasificacion[0].Puntos + " puntos.\n");

                Console.Write("Ingresa el alias a buscar: ");
                string busqueda = Console.ReadLine().ToLower();
                bool encontrado = false;

                for (int i = 0; i < clasificacion.Count; i++)
                {
                    if (clasificacion[i].Alias.ToLower() == busqueda)
                    {
                        Console.WriteLine("\nJugador encontrado:");
                        Console.WriteLine("Alias: " + clasificacion[i].Alias);
                        Console.WriteLine("Posición en ranking: #" + (i + 1));
                        Console.WriteLine("Puntos: " + clasificacion[i].Puntos);
                        Console.WriteLine("Eliminaciones: " + clasificacion[i].Eliminaciones);
                        Console.WriteLine("Asistencias: " + clasificacion[i].Asistencias);
                        Console.WriteLine("Posición final: " + clasificacion[i].Posicion);
                        Console.WriteLine("Daño: " + clasificacion[i].Danio);
                        encontrado = true;
                        break;
                    }
                }

                if (!encontrado)
                {
                    Console.WriteLine("Jugador no encontrado.");
                }
            }
        }
    }
}