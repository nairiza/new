using System;
using System.Collections.Generic;

namespace Gaming
{
    internal class Program
    {
        static void Main()
        {
            Queue<int> latencias = new Queue<int>(
                new[] { 48, 72, 115, 63, 130, 55, 91, 78, 85, 67, 102, 59 }
            );

            List<int> aceptadas = new List<int>();

            Stack<int> revision = new Stack<int>();

            Console.Write("Latencia maxima permitida: ");
            int limitePing = int.Parse(Console.ReadLine());

            Console.Write("Cantidad de integrantes: ");
            int cupos = int.Parse(Console.ReadLine());

            while (latencias.Count > 0 && aceptadas.Count < cupos)
            {
                int ping = latencias.Dequeue();
                if (ping <= limitePing)
                {
                    aceptadas.Add(ping);
                }
                else
                {
                    revision.Push(ping);
                }
            }

            Console.WriteLine("Latencias aceptadas: [" + string.Join(", ", aceptadas) + "]");
            Console.WriteLine("Solicitudes pendientes: [" + string.Join(", ", latencias) + "]");
            Console.WriteLine($"Conexiones rechazadas: {revision.Count}");

            if (revision.Count > 0)
            {
                int ultimoRechazado = revision.Peek();

                Console.WriteLine($"Última latencia rechazada: {ultimoRechazado}");
                if (ultimoRechazado <= limitePing + 30)
                {
                    Console.WriteLine("Resultado: habilitada para nueva prueba.");
                }
                else
                {
                    Console.WriteLine("Resultado: permanece descartada.");
                }
            }

            if (aceptadas.Count == cupos)
            {
                Console.WriteLine("Escuadrón completo.");
            }
            else
            {
                Console.WriteLine("No fue posible completar el escuadrón.");
            }
        }
    }
}
