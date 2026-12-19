using System;
using System.Collections.Generic;

namespace YouTubeShort
{
    internal class Program
    {
        public static void Main()
        {
            Console.Write("Creador: ");
            string creador = Console.ReadLine().Trim().ToLower();

            Console.Write("Titulo provisional: ");
            string titulo = Console.ReadLine().Trim();

            string tituloMayusculas = titulo.ToUpper();
            int longitud = titulo.Length;
            int limite = 60;
            string estado;

            if (longitud <= limite)
            {
                estado = "Dentro del limite simulado";
            }
            else
            {
                estado = "Supera el limite simulado";
            }

            string vistaPrevia;
            if (longitud > 25)
            {
                vistaPrevia = titulo.Substring(0, 25) + "...";
            }
            else
            {
                vistaPrevia = titulo;
            }

            int espacios = 0;
            for (int i = 0; i < titulo.Length; i++)
            {
                if (titulo[i] == ' ')
                {
                    espacios++;
                }
            }

            Console.WriteLine("Creador normalizado: " + creador);
            Console.WriteLine("Titulo limpio: " + titulo);
            Console.WriteLine("Titulo en mayusculas: " + tituloMayusculas);
            Console.WriteLine("Longitud: " + longitud + " caracteres");
            Console.WriteLine("Estado: " + estado);
            Console.WriteLine("Vista previa: " + vistaPrevia);
            Console.WriteLine("Espacios internos: " + espacios);
        }
    }
}