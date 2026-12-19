using System;
using System.Collections.Generic;

namespace Episodios
{
    internal class Program
    {
        static void Main()
        {
            List<int> episodiosGuardados = new List<int> { 3, 4, 5, 6, 7 };

            episodiosGuardados.Add(8);
            episodiosGuardados.Add(9);

            Queue<int> colaPendientes = new Queue<int>(episodiosGuardados);

            Stack<int> historial = new Stack<int>();

            Console.Write("Cuantos episodios veras hoy? ");
            int cantidadAVer = int.Parse(Console.ReadLine());

            if (cantidadAVer >= 1 && cantidadAVer <= colaPendientes.Count)

            {
                for (int i = 0; i < cantidadAVer; i++)
                {
                    int episodio = colaPendientes.Dequeue();

                    historial.Push(episodio);
                }

                Console.WriteLine("Episodios guardados: [" + string.Join(", ", episodiosGuardados) + "]"
                );

                Console.WriteLine($"Episodios vistos en la sesión: {cantidadAVer}");

                Console.WriteLine($"Último episodio visto: {historial.Peek()}");

                if (colaPendientes.Count > 0)
                {
                    Console.WriteLine($"Siguiente episodio pendiente: {colaPendientes.Peek()}");
                    Console.WriteLine("Cola restante: [" + string.Join(", ", colaPendientes) + "]");
                }
                else
                {
                    Console.WriteLine("No quedan episodios pendientes.");
                }
            }
            else
            {
                Console.WriteLine("Cantidad no válida para la sesión.");
            }
        }
    }
}
