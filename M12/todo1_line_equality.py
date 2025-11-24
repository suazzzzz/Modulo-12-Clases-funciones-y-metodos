"""
TODO #1: Método __eq__ para la clase Line

Descripción:
Escribe un método __eq__ para la clase Line que devuelva True si los objetos 
Line se refieren a objetos Point equivalentes, en cualquier orden.

Esto significa que una línea de (0,0) a (5,5) debe ser equivalente a una línea 
de (5,5) a (0,0) porque conectan los mismos puntos.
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
    
    def __eq__(self, otro):
        """
        Compara si dos líneas son equivalentes.
        
        Una línea es equivalente a otra si conecta los mismos puntos,
        sin importar el orden. Es decir:
        - Line(A, B) == Line(A, B)  -> True
        - Line(A, B) == Line(B, A)  -> True (mismo segmento, orden invertido)
        - Line(A, B) == Line(C, D)  -> False (diferentes puntos)
        
        Args:
            otro: El objeto con el que se compara
            
        Returns:
            bool: True si las líneas conectan los mismos puntos, False en caso contrario
        """
        # Primero verificamos que el otro objeto sea una instancia de Line
        if not isinstance(otro, Line):
            return False
        
        # Verificamos si los puntos coinciden en el mismo orden
        mismo_orden = (self.punto1 == otro.punto1 and self.punto2 == otro.punto2)
        
        # Verificamos si los puntos coinciden en orden inverso
        orden_inverso = (self.punto1 == otro.punto2 and self.punto2 == otro.punto1)
        
        # La línea es equivalente si coinciden en cualquiera de los dos órdenes
        return mismo_orden or orden_inverso


# --- Bloque de prueba ---
if __name__ == "__main__":
    print("=" * 60)
    print("PRUEBAS DEL MÉTODO __eq__ PARA LA CLASE LINE")
    print("=" * 60)
    
    # Creamos algunos puntos
    p1 = Point(0, 0)
    p2 = Point(5, 5)
    p3 = Point(10, 10)
    p4 = Point(0, 0)  # Mismo punto que p1, pero diferente objeto
    
    print("\nPuntos creados:")
    print(f"p1: {p1}")
    print(f"p2: {p2}")
    print(f"p3: {p3}")
    print(f"p4: {p4}")
    
    # Creamos algunas líneas
    linea1 = Line(p1, p2)
    linea2 = Line(p2, p1)  # Misma línea que linea1, pero orden inverso
    linea3 = Line(p4, p2)  # Misma línea que linea1 (p4 es equivalente a p1)
    linea4 = Line(p2, p3)  # Línea diferente
    
    print("\n" + "-" * 60)
    print("Líneas creadas:")
    print(f"linea1: {linea1}")
    print(f"linea2: {linea2}")
    print(f"linea3: {linea3}")
    print(f"linea4: {linea4}")
    
    # Pruebas de equivalencia
    print("\n" + "-" * 60)
    print("PRUEBAS DE EQUIVALENCIA:")
    print("-" * 60)
    
    print(f"\nlinea1 == linea2 (mismo orden): {linea1 == linea2}")
    print(f"Explicación: Ambas conectan Point(0,0) y Point(5,5)")
    
    print(f"\nlinea1 == linea3 (puntos equivalentes): {linea1 == linea3}")
    print(f"Explicación: p1 y p4 son equivalentes (mismas coordenadas)")
    
    print(f"\nlinea1 == linea4 (líneas diferentes): {linea1 == linea4}")
    print(f"Explicación: Conectan diferentes puntos")
    
    print(f"\nlinea1 == 'una cadena' (tipo diferente): {linea1 == 'una cadena'}")
    print(f"Explicación: No se puede comparar una Line con una cadena")
    
    # Prueba de identidad vs equivalencia
    print("\n" + "-" * 60)
    print("IDENTIDAD VS EQUIVALENCIA:")
    print("-" * 60)
    
    linea5 = linea1  # Misma referencia
    print(f"\nlinea1 is linea5 (identidad): {linea1 is linea5}")
    print(f"linea1 == linea5 (equivalencia): {linea1 == linea5}")
    print(f"Explicación: Son el mismo objeto en memoria")
    
    print(f"\nlinea1 is linea2 (identidad): {linea1 is linea2}")
    print(f"linea1 == linea2 (equivalencia): {linea1 == linea2}")
    print(f"Explicación: Son objetos diferentes pero equivalentes")
    
    print("\n" + "=" * 60)
    print("✅ Todas las pruebas completadas exitosamente")
    print("=" * 60)
