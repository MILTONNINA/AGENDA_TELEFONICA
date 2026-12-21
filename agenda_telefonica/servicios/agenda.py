from modelos.contacto import Contacto


class AgendaTelefonica:
    """
    Administra un vector de tamaño fijo de contactos y una matriz
    de resumen por categoría y condición de favorito.
    """

    CATEGORIAS = ["Familia", "Trabajo", "Otro"]

    def __init__(self, capacidad_maxima: int = 50):
        # Vector (arreglo unidimensional de tamaño fijo inicializado con None)
        self.__capacidad = capacidad_maxima
        self.__vector_contactos = [None] * capacidad_maxima
        self.__contador = 0

        # Matriz 3x2: Filas = Categorías (0: Familia, 1: Trabajo, 2: Otro)
        # Columnas = Estado Favorito (0: No Favorito, 1: Favorito)
        self.__matriz_resumen = [[0, 0] for _ in range(3)]

    def registrar_contacto(self, contacto: Contacto) -> bool:
        if self.__contador >= self.__capacidad:
            return False

        # Guardar en el vector en la posición actual
        self.__vector_contactos[self.__contador] = contacto
        self.__contador += 1

        # Actualizar la matriz de resumen
        fila = self.CATEGORIAS.index(contacto.get_categoria())
        columna = 1 if contacto.is_favorito() else 0
        self.__matriz_resumen[fila][columna] += 1
        return True

    def obtener_todos(self) -> list:
        # Retorna únicamente las posiciones ocupadas del vector
        return [self.__vector_contactos[i] for i in range(self.__contador)]

    def consultar_por_categoria(self, categoria: str) -> list:
        resultados = []
        for i in range(self.__contador):
            c = self.__vector_contactos[i]
            if c.get_categoria().lower() == categoria.lower():
                resultados.append(c)
        return resultados

    def obtener_matriz_resumen(self) -> list:
        return self.__matriz_resumen

    def get_total_contactos(self) -> int:
        return self.__contador