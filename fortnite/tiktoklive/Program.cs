using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace tiktoklive
{
        public string Usuario { get; set; }
        public string Comentario { get; set; }
        public int Regalos { get; set; }
    }

    public class Program
    {
        static void Main()
        {
            string[] usuarios = { "@NeoKai", "@LunaPixel", "@Code_Raven", "@MikaPlay", "@ZeroClip", "@AriNova", "@ByteQueen", "@GameFox", "@9NoxLive", "@GamePulse" };
            string[] comentarios = { "#Gaming increíble final", "@NeoKai ese combo fue brutal", "#gaming #Clutch otra ronda", "GG", "#GamingPro casi cuenta", "@MikaPlay revisa #Gaming", "#CLUTCH tremenda jugada", "gg #Gaming", "#Gaming victoria total", "!CLIP ace_final" };
            int[] regalos = { 150, 0, 320, 50, 80, 200, 450, 10, 90, 75 };

            int cantidad = usuarios.Length;
            bool datosValidos =
                comentarios.Length == cantidad &&
                regalos.Length == cantidad;

            if (!datosValidos)
            {
                Console.WriteLine("ERROR: los arreglos del reporte están desincronizados.");
            }
            else
            {
                List<ComentarioLive> datos = new List<ComentarioLive>();
                for (int i = 0; i < cantidad; i++)
                {
                    ComentarioLive comentario = new ComentarioLive
                    {
                        Usuario = usuarios[i],
                        Comentario = comentarios[i],
                        Regalos = regalos[i]
                    };
                    datos.Add(comentario);
                }

                Console.WriteLine("=== VALIDACIÓN DE USUARIOS ===");
                string patronUsuario = @"^@[a-zA-Z][a-zA-Z0-9_]*$";
                foreach (ComentarioLive c in datos)
                {
                    if (!Regex.IsMatch(c.Usuario, patronUsuario))
                    {
                        Console.WriteLine("Usuario inválido: " + c.Usuario);
                    }
                }

                Console.WriteLine("\n=== COMENTARIOS ORDENADOS POR LONGITUD Y USUARIO ===");
                var ordenados = datos.OrderByDescending(x => x.Comentario.Length).ThenBy(x => x.Usuario, StringComparer.OrdinalIgnoreCase).ToList();
                for (int i = 0; i < ordenados.Count; i++)
                {
                    Console.WriteLine((i + 1) + " - " + ordenados[i].Usuario + " | " + ordenados[i].Comentario + " | Regalos: " + ordenados[i].Regalos);
                }

                Console.WriteLine("\n=== BÚSQUEDA DE #Gaming ===");
                int coincidenciasGaming = 0;
                foreach (ComentarioLive c in datos)
                {
                    if (Regex.IsMatch(c.Comentario, @"#Gaming\b", RegexOptions.IgnoreCase))
                    {
                        coincidenciasGaming++;
                    }
                }
                Console.WriteLine("Total de comentarios con #Gaming: " + coincidenciasGaming);

                Console.WriteLine("\n=== BÚSQUEDA EXACTA 'GG' vs PARCIAL 'gg' ===");
                int exactosGG = 0;
                int parcialesGG = 0;
                foreach (ComentarioLive c in datos)
                {
                    if (Regex.IsMatch(c.Comentario, @"\bGG\b"))
                    {
                        exactosGG++;
                    }
                    if (c.Comentario.ToLower().Contains("gg"))
                    {
                        parcialesGG++;
                    }
                }
                Console.WriteLine("Coincidencias exactas 'GG': " + exactosGG);
                Console.WriteLine("Coincidencias parciales 'gg': " + parcialesGG);

                Console.WriteLine("\n=== SELECCIÓN DE PARTICIPANTES ELEGIBLES ===");
                List<ComentarioLive> elegibles = new List<ComentarioLive>();
                foreach (ComentarioLive c in datos)
                {
                    bool usuarioValido = Regex.IsMatch(c.Usuario, patronUsuario);
                    bool tieneGaming = Regex.IsMatch(c.Comentario, @"#Gaming\b", RegexOptions.IgnoreCase);
                    bool tieneRegalos = c.Regalos >= 100;

                    if (usuarioValido && tieneGaming && tieneRegalos)
                    {
                        elegibles.Add(c);
                    }
                }

                var elegiblesOrdenados = elegibles.OrderByDescending(x => x.Regalos).ToList();
                if (elegiblesOrdenados.Count > 0)
                {
                    Console.WriteLine("Primer puesto: " + elegiblesOrdenados[0].Usuario + " con " + elegiblesOrdenados[0].Regalos + " regalos.");
                }
                else
                {
                    Console.WriteLine("No hay participantes elegibles.");
                }
            }
        }
    }