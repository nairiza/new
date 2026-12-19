import sqlite3

class PeliculaRepositorio:
    def __init__(self, db_name="db_cine.sqlite"):
        # Se conecta a la base de datos
        self.conexion = sqlite3.connect(db_name)
        self.cursor = self.conexion.cursor()
        self._crear_tabla()

    def _crear_tabla(self):
        # Crea la tabla si no existe
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS peliculas (
                titulo TEXT PRIMARY KEY,
                boletos INTEGER
            )
        ''')
        # Verifica si está vacía para insertar los datos iniciales
        self.cursor.execute("SELECT COUNT(*) FROM peliculas")
        if self.cursor.fetchone()[0] == 0:
            datos_iniciales = [("Dune 2", 120), ("Intensamente 2", 210), ("Deadpool 3", 85)]
            self.cursor.executemany("INSERT INTO peliculas VALUES (?, ?)", datos_iniciales)
            self.conexion.commit()

    def obtener_todas(self):
        self.cursor.execute("SELECT titulo, boletos FROM peliculas")
        return self.cursor.fetchall()

    def obtener_por_titulo(self, titulo):
        self.cursor.execute("SELECT titulo, boletos FROM peliculas WHERE titulo LIKE ?", (titulo,))
        return self.cursor.fetchone()

    def actualizar_boletos(self, titulo, nuevos_boletos):
        self.cursor.execute("UPDATE peliculas SET boletos = ? WHERE titulo = ?", (nuevos_boletos, titulo))
        self.conexion.commit()