using System;
using System.Collections.Generic;

namespace discord
{
    public class Program
    {
        public static void Main()
        {
            Console.Write("Ingresa tu alias: ");
            string alias = Console.ReadLine().Trim();

            Console.Write("Cual es tu mensaje para unirte a la sala: ");
            string mensaje = Console.ReadLine().Trim();

            int longitudAlias = alias.Length;

            int espacios = 0;
            for (int i = 0; i < alias.Length; i++)
            {
                if (alias[i] == ' ')
                {
                    espacios++;
                }
            }

            Console.WriteLine("--- VERIFICACION DE INGRESO ---");
            Console.WriteLine("Alias: " + alias);

            if (longitudAlias >= 4 && longitudAlias <= 12 && espacios == 0)
            {
                Console.WriteLine("Alias valido: Si");
                string etiqueta = alias.Substring(0, 4).ToUpper() + "-" + longitudAlias;
                Console.WriteLine("Etiqueta: " + etiqueta);
                Console.WriteLine("Resultado: ACCESO ACEPTADO");
            }
            else
            {
                Console.WriteLine("Alias valido: No");
                Console.WriteLine("Etiqueta: N/A");
                Console.WriteLine("Resultado: ACCESO DENEGADO");
            }

            Console.WriteLine("Espacios internos: " + espacios);

            string vistaMensaje;
            if (mensaje.Length > 29)
            {
                vistaMensaje = mensaje.Substring(0, 29) + "...";
            }
            else
            {
                vistaMensaje = mensaje;
            }

            Console.WriteLine("Vista previa del mensaje: " + vistaMensaje);
        }
    }
}
