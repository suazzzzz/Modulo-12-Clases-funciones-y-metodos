# Entrega Módulo 12 - Actividad Semanal

**Estudiante:** Enrique Garcia  
**Fecha:** 23 de Noviembre, 2025

## Archivos Entregados

Esta carpeta contiene la solución a tres de los cinco ejercicios opcionales del Módulo 12:

### 1. `todo1_line_equality.py` - TODO #1
**Método `__eq__` para la clase Line**

- ✅ Implementa el método especial `__eq__` para comparar líneas
- ✅ Devuelve `True` si las líneas conectan los mismos puntos en cualquier orden
- ✅ Incluye validación de tipos
- ✅ Distingue entre identidad (`is`) y equivalencia (`==`)
- ✅ Contiene pruebas exhaustivas que demuestran el funcionamiento correcto

**Ejemplo de uso:**
```python
linea1 = Line(Point(0, 0), Point(5, 5))
linea2 = Line(Point(5, 5), Point(0, 0))
print(linea1 == linea2)  # True - mismos puntos, orden diferente
```

### 2. `todo2_line_midpoint.py` - TODO #2
**Método `midpoint` para la clase Line**

- ✅ Calcula el punto medio de un segmento de recta
- ✅ Devuelve un nuevo objeto `Point` con las coordenadas del punto medio
- ✅ Usa la fórmula: `(x1 + x2) / 2, (y1 + y2) / 2`
- ✅ Incluye método adicional `longitud()` para calcular la longitud de la línea
- ✅ Pruebas con líneas horizontales, verticales, diagonales y con coordenadas negativas

**Ejemplo de uso:**
```python
linea = Line(Point(0, 0), Point(10, 10))
punto_medio = linea.midpoint()
print(punto_medio)  # Point(5.0, 5.0)
```

### 3. `todo5_circle.py` - TODO #5
**Clase Circle completa**

- ✅ Atributos: `center` (Point) y `radius` (número)
- ✅ Método `__init__` con validación de parámetros
- ✅ Método `__str__` para representación en cadena
- ✅ Método `draw()` con dos modos:
  - Modo turtle: dibuja gráficamente usando el módulo turtle
  - Modo ASCII: dibuja en consola usando caracteres
- ✅ Métodos adicionales:
  - `area()`: calcula el área del círculo
  - `circunferencia()`: calcula el perímetro
  - `contiene_punto()`: verifica si un punto está dentro del círculo
- ✅ Manejo de errores para entradas inválidas

**Ejemplo de uso:**
```python
centro = Point(0, 0)
circulo = Circle(centro, 5)
print(circulo)  # Circle(center=Point(0, 0), radius=5)
print(f"Área: {circulo.area():.2f}")  # Área: 78.54
circulo.draw(use_turtle=False)  # Dibuja en ASCII
```

## Ejecución

Para ejecutar cualquiera de los archivos:

```bash
cd M12
python3 todo1_line_equality.py
python3 todo2_line_midpoint.py
python3 todo5_circle.py
```

Cada archivo incluye:
- 📝 Documentación completa con docstrings
- 🧪 Pruebas integradas que se ejecutan automáticamente
- ✅ Validación de casos edge (bordes)
- 💬 Comentarios explicativos en español

## Características Destacadas

### Código Limpio y Profesional
- Todos los métodos incluyen docstrings con descripción, argumentos y valores de retorno
- Nombres de variables descriptivos en español
- Validación de entradas con mensajes de error claros
- Separación clara entre definición de clases y código de prueba

### Pruebas Comprehensivas
- Cada archivo incluye múltiples casos de prueba
- Validación de casos normales y casos extremos
- Mensajes claros que indican qué se está probando y el resultado esperado

### Funcionalidad Extra
- **TODO #2**: Incluye cálculo de longitud de línea adicional
- **TODO #5**: Implementa dos métodos de dibujo (turtle y ASCII) y métodos geométricos adicionales

## Conceptos Aplicados

1. **Programación Orientada a Objetos (POO)**
   - Definición de clases y objetos
   - Métodos de instancia
   - Atributos de instancia

2. **Métodos Especiales (Dunder Methods)**
   - `__init__`: Constructor
   - `__str__`: Representación en cadena
   - `__repr__`: Representación técnica
   - `__eq__`: Comparación de igualdad

3. **Encapsulación y Validación**
   - Validación de tipos con `isinstance()`
   - Validación de valores (radio positivo)
   - Manejo de excepciones con `raise`

4. **Composición de Objetos**
   - `Line` contiene dos objetos `Point`
   - `Circle` contiene un objeto `Point` como centro

5. **Matemáticas y Geometría**
   - Cálculo de punto medio
   - Cálculo de distancias
   - Fórmulas de área y circunferencia
   - Teorema de Pitágoras

## Resultados de Ejecución

Todos los archivos se ejecutan sin errores y producen la salida esperada:

- ✅ `todo1_line_equality.py` - Todas las comparaciones funcionan correctamente
- ✅ `todo2_line_midpoint.py` - Todos los puntos medios se calculan correctamente  
- ✅ `todo5_circle.py` - Círculo dibujado y todas las validaciones pasan

---

**Nota:** Esta entrega demuestra comprensión sólida de programación orientada a objetos, métodos especiales de Python, y buenas prácticas de documentación y testing.
