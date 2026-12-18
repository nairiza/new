from operaciones import (
    consultar_disponibilidad_categoria,
    leer_entrada_segura,
    listar_inventario,
    obtener_inventario_inicial,
    registrar_devolucion,
    registrar_equipo,
    registrar_prestamo,
)
from validaciones import validar_opcion_menu

OPCIONES_MENU = ("1", "2", "3", "4", "5", "6")


def mostrar_menu():
    # Imprime el menu principal de opciones del sistema de prestamos
    print("\n" + "=" * 60)
    print("         LABTECH - SISTEMA MODULAR DE PRESTAMOS")
    print("=" * 60)
    print("1. Registrar nuevo equipo")
    print("2. Registrar prestamo de equipo")
    print("3. Registrar devolucion de equipo")
    print("4. Listar inventario y disponibilidad")
    print("5. Consultar disponibilidad por categoria")
    print("6. Salir del programa")
    print("-" * 60)


def ejecutar_sistema():
    # Inicializa el inventario y controla el ciclo principal capturando excepciones
    equipos = obtener_inventario_inicial()

    try:
        while True:
            mostrar_menu()
            opcion = validar_opcion_menu(
                leer_entrada_segura("Seleccione una opcion (1-6): "),
                OPCIONES_MENU,
            )

            if opcion == "1":
                registrar_equipo(equipos)
            elif opcion == "2":
                registrar_prestamo(equipos)
            elif opcion == "3":
                registrar_devolucion(equipos)
            elif opcion == "4":
                listar_inventario(equipos)
            elif opcion == "5":
                consultar_disponibilidad_categoria(equipos)
            elif opcion == "6":
                print("\n[EXITO] Sesion finalizada. Gracias por utilizar LabTech.")
                break
            else:
                print("[ERROR] Opcion invalida. Ingrese un numero entero del 1 al 6.")
    except (KeyboardInterrupt, EOFError):
        print("\n[AVISO] Ejecucion interrumpida de forma segura. Cerrando LabTech...")
    except Exception as error:
        print(f"\n[ERROR] Fallo inesperado controlado: {error}")


if __name__ == "__main__":
    ejecutar_sistema()