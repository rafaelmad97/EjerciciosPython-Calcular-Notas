# Documentación de la Solución

## 1. Descripción del problema
Se requiere un sistema que permita calcular el promedio de notas de varios estudiantes, clasificar su rendimiento académico y mostrar estadísticas agregadas. El sistema debe recibir las notas de cada estudiante, calcular su promedio y determinar si el estudiante aprueba, reprueba o se ubica en una categoría media.

## 2. Análisis del problema
- **Entrada**:
  - Número de estudiantes.
  - Número de cortes o periodos evaluativos.
  - Notas numéricas por estudiante en cada corte.

- **Salida**:
  - Estadísticas finales: cantidad de estudiantes en cada categoría (superior, medio, reprobado).

- **Restricciones**:
  - Las notas deben ser valores numéricos entre 0.0 y 5.0.
  - El promedio se calcula como la suma de las notas dividido por la cantidad de cortes.
  - Clasificación:
    - Promedio ≥ 4.0 → superior.
    - 3.0 ≤ promedio < 4.0 → medio.
    - Promedio < 3.0 → reprobado.

## 3. Diseño de la solución
Se implementaron tres clases principales:

- `CalculadoraNotas`: clase estática que calcula el promedio de una lista de notas.
- `EstadisticasAlumnos`: clase que registra la cantidad de estudiantes en cada categoría.
- `View`: clase que gestiona la interacción por consola con el usuario.

El flujo general es:
1. Solicitar número de estudiantes y cortes.
2. Solicitar notas por estudiante.
3. Calcular promedio.
4. Clasificar y registrar el resultado.
5. Mostrar estadísticas finales.

### Principios aplicados:
- **SRP (Single Responsibility)**: cada clase tiene una única responsabilidad: cálculo, clasificación o visualización.
- **OCP (Open/Closed Principle)**: el sistema puede extenderse sin modificar clases existentes (por ejemplo, agregar nuevas categorías).
- **LSP (Liskov Substitution)**: las clases pueden ser sustituidas por otras con la misma interfaz sin romper el sistema.
- **ISP (Interface Segregation)**: cada clase expone solo los métodos que necesita.
- **DIP (Dependency Inversion)**: parcialmente aplicado; se puede mejorar inyectando dependencias en lugar de instanciarlas directamente.

## 4. Validación de la solución
Se desarrollaron pruebas unitarias con `unittest` que cubren los siguientes casos:

### `CalculadoraNotas`
- Cálculo correcto del promedio con valores enteros y decimales.
- Manejo de listas vacías (genera excepción esperada).

### `EstadisticasAlumnos`
- Clasificación correcta en cada categoría.
- Registro acumulado de múltiples estudiantes.

### `View`
- Conversión segura de entradas numéricas.
- Manejo de entradas inválidas.

Todas las pruebas pasaron correctamente, lo que valida la lógica implementada.

## 5. Posibles mejoras
- Validar que las notas estén dentro del rango permitido (0.0 a 5.0).
- Separar la lógica de control en una clase `ControladorNotas`.
- Permitir entrada desde archivo o base de datos.
- Integrar con una interfaz gráfica o API REST.
- Agregar persistencia de resultados y exportación de estadísticas.
- Clasificar estudiantes por nombre o ID.

## 6. Conclusión
La solución cumple con los requisitos funcionales, está documentada y validada mediante pruebas unitarias. Es clara, modular y extensible para futuras funcionalidades como persistencia, visualización avanzada o integración con sistemas externos. El diseño respeta principios SOLID y buenas prácticas de programación orientada a objetos.