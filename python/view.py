from src.CalculadoraNotas import CalculadoraNotas
from src.EstadisticasAlumnos import EstadisticasAlumnos


class View:
    """
    Representación de la clase que brinda la interfaz visual de consola
    """

    @staticmethod
    def mostrarResultado(obj: EstadisticasAlumnos):
        """
        MostrarResultado

        Visualiza el conteo de estudiantes que almacena el objeto de tipo CalculadoraNotas

        Params:
            Obj - CalculadoraNotas
        """
        print(
            f"\n Alumnos que pasan de superior a 3: {obj.alumnos_superiores} \n Alumnos que sacan 3.0: {obj.alumnos_medios} \n Alumnos reprobados: {obj.alumnos_reprobados}"
        )

    @staticmethod
    def solicitarDato(label):
        """
        SolicitarNota

        Esta función solicita a el usuario datos por pantalla

        Params:
            label - enunciado personalizado para el input de notas.

        Returns:
           input - devuelve el input en cadena de texto
        """
        return input(label)

    @staticmethod
    def toNumber(number, integer=False):
        try:
            if integer:
                return int(number)
            return float(number)
        except:
            print("No se pudo convertir el texto ingresado")

    def run(self):
        """
        Metodo que utiliza todos los metodos para brindar la interfaz grafica
        """
        estadisticasAlumnos = EstadisticasAlumnos()
        numeroAlumnos = self.toNumber(
            self.solicitarDato("Ingrese el Numero de alumnos:   "), True
        )
        numero_semestres = self.toNumber(
            self.solicitarDato("Ingrese Numero de cortes:   "), True
        )

        for i in range(numeroAlumnos):
            notaAlumno = []
            for j in range(numero_semestres):
                Nota = self.toNumber(self.solicitarDato(f"Ingrese Nota {j+1}:   "))
                notaAlumno.append(Nota)
            estadisticasAlumnos.validarNotaAlumno(
                CalculadoraNotas.calcularPromedioNota(notaAlumno)
            )
        self.mostrarResultado(estadisticasAlumnos)
