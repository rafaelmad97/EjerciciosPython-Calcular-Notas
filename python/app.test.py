import unittest
from src.CalculadoraNotas import CalculadoraNotas
from src.EstadisticasAlumnos import EstadisticasAlumnos
from view import View


class TestCalculadoraNotas(unittest.TestCase):
    def test_promedio_basico(self):
        notas = [3.0, 4.0, 5.0]
        resultado = CalculadoraNotas.calcularPromedioNota(notas)
        self.assertEqual(resultado, 4.0)

    def test_promedio_con_decimales(self):
        notas = [2.5, 3.5, 4.0]
        resultado = CalculadoraNotas.calcularPromedioNota(notas)
        self.assertAlmostEqual(resultado, 3.3333, places=4)

    def test_promedio_lista_vacia(self):
        with self.assertRaises(ZeroDivisionError):
            CalculadoraNotas.calcularPromedioNota([])


class TestEstadisticasAlumnos(unittest.TestCase):
    def setUp(self):
        self.estadisticas = EstadisticasAlumnos()

    def test_registro_superior(self):
        self.estadisticas.validarNotaAlumno(4.5)
        self.assertEqual(self.estadisticas.alumnos_superiores, 1)

    def test_registro_medio(self):
        self.estadisticas.validarNotaAlumno(3.0)
        self.assertEqual(self.estadisticas.alumnos_medios, 1)

    def test_registro_reprobado(self):
        self.estadisticas.validarNotaAlumno(2.9)
        self.assertEqual(self.estadisticas.alumnos_reprobados, 1)

    def test_registro_multiple(self):
        notas = [4.2, 3.5, 2.0]
        for nota in notas:
            self.estadisticas.validarNotaAlumno(nota)
        self.assertEqual(self.estadisticas.alumnos_superiores, 1)
        self.assertEqual(self.estadisticas.alumnos_medios, 1)
        self.assertEqual(self.estadisticas.alumnos_reprobados, 1)


class TestView(unittest.TestCase):
    def test_convertir_a_numero_entero(self):
        resultado = View.toNumber("5", integer=True)
        self.assertEqual(resultado, 5)

    def test_convertir_a_numero_decimal(self):
        resultado = View.toNumber("3.7")
        self.assertEqual(resultado, 3.7)

    def test_convertir_a_numero_invalido(self):
        resultado = View.toNumber("abc")
        self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main(verbosity=2)
