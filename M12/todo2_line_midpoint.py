"""
TODO #2: Método midpoint para la clase Line

Descripción:
Escribe un método Line llamado midpoint que calcule el punto medio de un segmento 
de recta y devuelva el resultado como un objeto Point.

El punto medio se calcula como:
- x_medio = (x1 + x2) / 2
- y_medio = (y1 + y2) / 2
"""


class Point:
    """Representa un punto en un plano 2D."""
    
    def __init__(self, x=0, y=0):
        """
        Inicializa un punto con coordenadas x e y.
        
        Args:
            x (int/float): Coordenada x del punto (por defecto 0)
            y (int/float): Coordenada y del punto (por defecto 0)
        """
        self.x = x
        self.y = y
    
    def __str__(self):
        """Devuelve una representación en cadena del punto."""
        return f"Point({self.x}, {self.y})"
    
    def __repr__(self):
        """Devuelve una representación técnica del punto."""
        return f"Point({self.x}, {self.y})"
    
    def __eq__(self, otro):
        """
        Compara si dos puntos son equivalentes.
        
        Args:
            otro: El objeto con el que se compara
            
        Returns:
            bool: True si tienen las mismas coordenadas, False en caso contrario
        """
        if not isinstance(otro, Point):
            return False
        return self.x == otro.x and self.y == otro.y


class Line:
    """Representa una línea entre dos puntos."""
    
    def __init__(self, punto1, punto2):
        """
        Inicializa una línea con dos puntos.
        
        Args:
            punto1 (Point): Primer punto de la línea
            punto2 (Point): Segundo punto de la línea
        """
        self.punto1 = punto1
        self.punto2 = punto2
    
    def __str__(self):
        """Devuelve una representación en cadena de la línea."""
        return f"Line from {self.punto1} to {self.punto2}"
    
    def midpoint(self):
        """
        Calcula el punto medio del segmento de recta.
        
        El punto medio se encuentra exactamente a la mitad de la distancia
        entre los dos puntos que definen la línea.
        
        Fórmula:
            x_medio = (x1 + x2) / 2
            y_medio = (y1 + y2) / 2
        
        Returns:
            Point: Un nuevo objeto Point que representa el punto medio
        """
        # Calcular la coordenada x del punto medio
        x_medio = (self.punto1.x + self.punto2.x) / 2
        
        # Calcular la coordenada y del punto medio
        y_medio = (self.punto1.y + self.punto2.y) / 2
        
        # Crear y devolver un nuevo objeto Point con las coordenadas del punto medio
        return Point(x_medio, y_medio)
    
    def longitud(self):
        """
        Calcula la longitud de la línea usando el teorema de Pitágoras.
        
        Returns:
            float: La longitud de la línea
        """
        import math
        dx = self.punto2.x - self.punto1.x
        dy = self.punto2.y - self.punto1.y
        return math.sqrt(dx**2 + dy**2)


# --- Bloque de prueba ---
if __name__ == "__main__":
    print("=" * 60)
    print("PRUEBAS DEL MÉTODO MIDPOINT PARA LA CLASE LINE")
    print("=" * 60)
    
    # Prueba 1: Línea horizontal
    print("\n" + "-" * 60)
    print("PRUEBA 1: Línea horizontal")
    print("-" * 60)
    p1 = Point(0, 5)
    p2 = Point(10, 5)
    linea_horizontal = Line(p1, p2)
    
    print(f"Línea: {linea_horizontal}")
    punto_medio = linea_horizontal.midpoint()
    print(f"Punto medio: {punto_medio}")
    print(f"Esperado: Point(5.0, 5.0)")
    print(f"✓ Correcto" if punto_medio == Point(5.0, 5.0) else "✗ Incorrecto")
    
    # Prueba 2: Línea vertical
    print("\n" + "-" * 60)
    print("PRUEBA 2: Línea vertical")
    print("-" * 60)
    p3 = Point(7, 0)
    p4 = Point(7, 14)
    linea_vertical = Line(p3, p4)
    
    print(f"Línea: {linea_vertical}")
    punto_medio = linea_vertical.midpoint()
    print(f"Punto medio: {punto_medio}")
    print(f"Esperado: Point(7.0, 7.0)")
    print(f"✓ Correcto" if punto_medio == Point(7.0, 7.0) else "✗ Incorrecto")
    
    # Prueba 3: Línea diagonal
    print("\n" + "-" * 60)
    print("PRUEBA 3: Línea diagonal")
    print("-" * 60)
    p5 = Point(0, 0)
    p6 = Point(10, 10)
    linea_diagonal = Line(p5, p6)
    
    print(f"Línea: {linea_diagonal}")
    punto_medio = linea_diagonal.midpoint()
    print(f"Punto medio: {punto_medio}")
    print(f"Esperado: Point(5.0, 5.0)")
    print(f"✓ Correcto" if punto_medio == Point(5.0, 5.0) else "✗ Incorrecto")
    
    # Prueba 4: Línea con coordenadas negativas
    print("\n" + "-" * 60)
    print("PRUEBA 4: Línea con coordenadas negativas")
    print("-" * 60)
    p7 = Point(-5, -3)
    p8 = Point(5, 3)
    linea_negativa = Line(p7, p8)
    
    print(f"Línea: {linea_negativa}")
    punto_medio = linea_negativa.midpoint()
    print(f"Punto medio: {punto_medio}")
    print(f"Esperado: Point(0.0, 0.0)")
    print(f"✓ Correcto" if punto_medio == Point(0.0, 0.0) else "✗ Incorrecto")
    
    # Prueba 5: Línea con decimales
    print("\n" + "-" * 60)
    print("PRUEBA 5: Línea con coordenadas decimales")
    print("-" * 60)
    p9 = Point(1.5, 2.5)
    p10 = Point(4.5, 8.5)
    linea_decimal = Line(p9, p10)
    
    print(f"Línea: {linea_decimal}")
    punto_medio = linea_decimal.midpoint()
    print(f"Punto medio: {punto_medio}")
    print(f"Esperado: Point(3.0, 5.5)")
    print(f"✓ Correcto" if punto_medio == Point(3.0, 5.5) else "✗ Incorrecto")
    
    # Demostración adicional: Visualización de puntos medios
    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN: Múltiples líneas y sus puntos medios")
    print("=" * 60)
    
    lineas = [
        Line(Point(0, 0), Point(8, 6)),
        Line(Point(2, 3), Point(6, 11)),
        Line(Point(-4, -2), Point(4, 2))
    ]
    
    for i, linea in enumerate(lineas, 1):
        medio = linea.midpoint()
        longitud = linea.longitud()
        print(f"\nLínea {i}: {linea}")
        print(f"  Punto medio: {medio}")
        print(f"  Longitud: {longitud:.2f} unidades")
    
    print("\n" + "=" * 60)
    print("✅ Todas las pruebas completadas exitosamente")
    print("=" * 60)
