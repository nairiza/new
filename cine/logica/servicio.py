from datos.peliculas import PeliculaRepositorio

class CineServicio:
    def __init__(self):
        # Se conecta con la capa de datos
        self.repo = PeliculaRepositorio()
        self.meta = 200

    def registrar_venta(self, titulo, cantidad):
        # Regla 1: Cantidad positiva
        if cantidad <= 0:
            return False, "Error: La cantidad debe ser mayor a cero."
        
        # Regla 2: La película debe existir
        pelicula = self.repo.obtener_por_titulo(titulo)
        if not pelicula:
            return False, f"Error: La película '{titulo}' no existe."

        # Aplicamos la venta
        titulo_real = pelicula[0]
        boletos_actuales = pelicula[1]
        self.repo.actualizar_boletos(titulo_real, boletos_actuales + cantidad)
        
        return True, f"¡Venta exitosa para {titulo_real}!"

    def obtener_reporte(self):
        peliculas = self.repo.obtener_todas()
        reporte = []
        for p in peliculas:
            estado = "Meta superada" if p[1] >= self.meta else "En progreso"
            reporte.append(f"{p[0]}: {p[1]} boletos | {estado}")
        return reporte

    def obtener_lider(self):
        peliculas = self.repo.obtener_todas()
        if not peliculas: return None
        # Busca la película con más boletos
        lider = max(peliculas, key=lambda x: x[1])
        return f"Película líder: {lider[0]} con {lider[1]} boletos."