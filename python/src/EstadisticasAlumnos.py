class EstadisticasAlumnos:
    """
    Clase que representa la cantidad de alumnos

    Atributos:
        AlumnosSuperiores: Almacena la cantidad de alumnos con la nota superior a 3
        AlumnosMedios: Almacena la cantidad de alumnos con la nota de 3
        AlumnosReprobados: Almacena la cantidad de alumnos con la nota por debajo de 3

    """

    def __init__(self):
        """
        Constructor de la clase
        Inicializa los atributos de la clase
        """
        self.alumnos_superiores = 0
        self.alumnos_medios = 0
        self.alumnos_reprobados = 0

    def validarNotaAlumno(self, nota):
        """
        ValidarNota

        Valida la nota para hacer un incremento de las cantidad de estudiantes que almacena el obj CalculadoraNotas

        Params:
            Obj - CalculadoraNotas:  Se recibe la instancia del objeto CalculadoraNotas
            nota - Nota promedio final
        """
        if nota >= 4:
            self.alumnos_superiores += 1
        if nota < 4 and nota >= 3:
            self.alumnos_medios += 1
        if nota < 3:
            self.alumnos_reprobados += 1
