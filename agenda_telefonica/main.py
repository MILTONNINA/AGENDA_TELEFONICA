from modelos.contacto import Contacto
from servicios.agenda import AgendaTelefonica


def leer_entero(mensaje: str, minimo: int = None, maximo: int = None) -> int:
    """Valida que la entrada del usuario sea un número entero en un rango."""
    while True:
        try:
            valor = int(input(mensaje))  # Conversión str -> int
            if (minimo is not None and valor < minimo) or (maximo is not None and valor > maximo):
                print(f"Error: Ingrese un número entre {minimo} y {maximo}.")
                continue
            return valor
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")


def seleccionar_categoria() -> str:
    print("Seleccione categoría:")
    print("1. Familia")
    print("2. Trabajo")
    print("3. Otro")
    opcion = leer_entero("Opción (1-3): ", 1, 3)
    return AgendaTelefonica.CATEGORIAS[opcion - 1]


def registrar(agenda: AgendaTelefonica):
    print("\n--- REGISTRAR NUEVO CONTACTO ---")
    nombres = input("Nombres completos: ").strip()
    if not nombres:
        print("Error: El nombre no puede estar vacío.")
        return

    telefono = input("Número telefónico (10 dígitos): ").strip()
    if not (telefono.isdigit() and len(telefono) == 10):
        print("Error: El teléfono debe contener exactamente 10 dígitos numéricos.")
        return

    correo = input("Correo electrónico: ").strip()
    if "@" not in correo or "." not in correo:
        print("Error: Formato de correo inválido.")
        return

    categoria = seleccionar_categoria()
    edad = leer_entero("Edad: ", 1, 120)

    fav_input = input("¿Es contacto favorito? (S/N): ").strip().upper()
    while fav_input not in ("S", "N"):
        fav_input = input("Error: Ingrese únicamente 'S' o 'N': ").strip().upper()
    favorito = (fav_input == "S")

    inicial = nombres[0]
    nuevo_contacto = Contacto(nombres, telefono, correo, categoria, edad, favorito, inicial)

    if agenda.registrar_contacto(nuevo_contacto):
        print("¡Contacto registrado exitosamente!")
    else:
        print("Error: La agenda ha alcanzado su capacidad máxima.")


def visualizar(agenda: AgendaTelefonica):
    print("\n--- LISTA DE CONTACTOS ---")
    contactos = agenda.obtener_todos()
    if not contactos:
        print("No hay contactos registrados.")
        return
    for i, c in enumerate(contactos, start=1):
        print(f"{i}. {c}")


def consultar(agenda: AgendaTelefonica):
    print("\n--- CONSULTAR POR CATEGORÍA ---")
    categoria = seleccionar_categoria()
    resultados = agenda.consultar_por_categoria(categoria)
    if not resultados:
        print(f"No hay contactos en la categoría '{categoria}'.")
        return
    for c in resultados:
        print(c)


def mostrar_reporte(agenda: AgendaTelefonica):
    print("\n--- REPORTE DE RESUMEN (MATRIZ) ---")
    matriz = agenda.obtener_matriz_resumen()
    print(f"{'Categoría':<12} | {'No Favorito':<12} | {'Favorito':<10} | {'Total':<6}")
    print("-" * 48)
    for i, cat in enumerate(AgendaTelefonica.CATEGORIAS):
        no_fav = matriz[i][0]
        fav = matriz[i][1]
        total_fila = no_fav + fav
        print(f"{cat:<12} | {no_fav:<12} | {fav:<10} | {total_fila:<6}")
    print("-" * 48)
    print(f"Total general de contactos: {agenda.get_total_contactos()}")


def main():
    agenda = AgendaTelefonica(capacidad_maxima=50)
    while True:
        print("\n===== AGENDA TELEFÓNICA =====")
        print("1. Registrar contacto")
        print("2. Visualizar todos los contactos")
        print("3. Consultar por categoría")
        print("4. Mostrar reporte de resumen")
        print("5. Salir")
        opcion = leer_entero("Seleccione una opción: ", 1, 5)

        if opcion == 1:
            registrar(agenda)
        elif opcion == 2:
            visualizar(agenda)
        elif opcion == 3:
            consultar(agenda)
        elif opcion == 4:
            mostrar_reporte(agenda)
        elif opcion == 5:
            print("Saliendo del sistema...")
            break


if __name__ == "__main__":
    main()