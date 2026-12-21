class Contacto:
    """
    Representa un registro (estructura) de un contacto telefónico.
    Aplica encapsulamiento usando atributos privados (__).
    """

    def __init__(self, nombres: str, telefono: str, correo: str,
                 categoria: str, edad: int, favorito: bool, inicial: str):
        self.__nombres = nombres          # Texto (str)
        self.__telefono = telefono        # Texto (str) para conservar ceros a la izquierda
        self.__correo = correo            # Texto (str)
        self.__categoria = categoria      # Texto (str): 'Familia', 'Trabajo', 'Otro'
        self.__edad = int(edad)           # Entero (int) - Conversión de tipo explícita
        self.__favorito = bool(favorito)  # Lógico (bool)
        self.__inicial = inicial[0].upper()  # Carácter (char equivalente en Python)
        self.__indice_prioridad = float(1.0 if favorito else 0.5)  # Real (float)

    # --- Getters y Setters (Encapsulamiento) ---
    def get_nombres(self) -> str:
        return self.__nombres

    def get_telefono(self) -> str:
        return self.__telefono

    def get_correo(self) -> str:
        return self.__correo

    def get_categoria(self) -> str:
        return self.__categoria

    def get_edad(self) -> int:
        return self.__edad

    def is_favorito(self) -> bool:
        return self.__favorito

    def get_inicial(self) -> str:
        return self.__inicial

    def get_indice_prioridad(self) -> float:
        return self.__indice_prioridad

    def __str__(self) -> str:
        estado_fav = "Sí" if self.__favorito else "No"
        return (f"[{self.__inicial}] {self.__nombres} | Tel: {self.__telefono} | "
                f"Correo: {self.__correo} | Categoría: {self.__categoria} | "
                f"Edad: {self.__edad} | Favorito: {estado_fav} | "
                f"Prioridad: {self.__indice_prioridad}")