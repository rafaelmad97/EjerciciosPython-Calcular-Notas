class CalculadoraNotas:
    @staticmethod
    def calcularPromedioNota(notas: list[float]):
        """
        Calcula el promedio de una lista de notas.

        Parámetros:
            notas (list[float]): Lista de notas numéricas.

        Retorna:
            float: Promedio calculado.
        """

        size = len(notas)
        sumaNotas = sum(notas)
        return sumaNotas / size
