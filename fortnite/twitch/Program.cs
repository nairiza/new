using System;

namespace twitch
{
    public class MensajeChat
    {
        public string Usuario { get; set; }
        public string Mensaje { get; set; }
        public int Bits { get; set; }
    }

    public class Program
    {
        static void Main()
        {
            string[] usuarios = { "NovaByte", "PixelRush", "CodeRaven", "LunaDev", "ZeroLag", "ByteStorm", "NeoWolf", "GamePulse" };
            string[] mensajes = { "!clip clutch_final", "GG tremenda partida", "@LunaDev revisa el mapa", "lrank", "error de audio en stream", "!duo @NeoWolf", "Buen stream, GG", "!CLIP ace_final" };
            int[] bits = { 100, 0, 50, 0, 25, 200, 10, 75 };

            int cantidad = usuarios.Length;
            bool datosValidos =
                mensajes.Length == cantidad &&
                bits.Length == cantidad;

            if (!datosValidos)
            {
                Console.WriteLine("ERROR: los arreglos del reporte están desincronizados.");
            }
            else
            {
                List<MensajeChat> chat = new List<MensajeChat>();
                for (int i = 0; i < cantidad; i++)
                {
                    MensajeChat mensaje = new MensajeChat
                    {
                        Usuario = usuarios[i],
                        Mensaje = mensajes[i],
                        Bits = bits[i]
                    };
                    chat.Add(mensaje);
                }

                Console.WriteLine("=== VISTA DEL CHAT ORDENADA ALFABÉTICAMENTE ===");
                var ordenados = chat.OrderBy(x => x.Usuario, StringComparer.OrdinalIgnoreCase).ToList();
                for (int i = 0; i < ordenados.Count; i++)
                {
                    Console.WriteLine((i + 1) + " - " + ordenados[i].Usuario + " | " + ordenados[i].Mensaje + " | Bits: " + ordenados[i].Bits);
                }

                Console.WriteLine("\n=== DETECCIÓN DE COMANDOS VÁLIDOS ===");
                int comandosValidos = 0;
                int comandosClip = 0;
                foreach (MensajeChat msg in chat) 
                {
                    if (msg.Mensaje.StartsWith("!"))
                    {
                        string[] partes = msg.Mensaje.Split(' ');
                        string comando = partes[0];
                        if (comando.Length > 1 && comando.Substring(1).All(char.IsLetter))
                        {
                            comandosValidos++;
                            if (comando.ToLower() == "!clip")
                            {
                                comandosClip++;
                            }
                        }
                    }
                }
                Console.WriteLine("Total de comandos válidos: " + comandosValidos);
                Console.WriteLine("Total de comandos !clip: " + comandosClip);

                Console.WriteLine("\n=== BÚSQUEDA DE 'GG' EN MENSAJES ===");
                int coincidenciasGG = 0;
                foreach (MensajeChat msg in chat)
                {
                    if (msg.Mensaje.ToLower().Contains("gg"))
                    {
                        coincidenciasGG++;
                    }
                }
                Console.WriteLine("Total de mensajes que contienen 'gg': " + coincidenciasGG);

                Console.WriteLine("\n=== BÚSQUEDA DE USUARIO 'coderaven' ===");
                string busqueda = "coderaven";
                bool encontrado = false;
                foreach (MensajeChat msg in chat)
                {
                    if (msg.Usuario.ToLower() == busqueda)
                    {
                        Console.WriteLine("Jugador encontrado:");
                        Console.WriteLine("Alias: " + msg.Usuario);
                        Console.WriteLine("Mensaje: " + msg.Mensaje);
                        Console.WriteLine("Bits: " + msg.Bits);
                        encontrado = true;
                        break;
                    }
                }
                if (!encontrado)
                {
                    Console.WriteLine("Usuario no encontrado.");
                }
            }
        }
    }
