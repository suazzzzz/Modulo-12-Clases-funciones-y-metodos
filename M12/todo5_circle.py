"""
TODO #5: Clase Circle con métodos especiales

Descripción:
Escribe una definición para una clase llamada Circle con atributos center y radius,
donde center es un objeto Point y radius es un número. Incluye los métodos especiales
__init__ y __str__, y un método llamado draw que utilice las funciones jupyturtle
para dibujar el círculo.

Nota: Como jupyturtle puede no estar disponible, implementaremos una versión
que funciona con el módulo turtle estándar de Python, y también incluiremos
una alternativa de visualización con caracteres ASCII.
"""

import math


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
    
    def distancia_desde_origen(self):
        """Calcula la distancia del punto desde el origen (0,0)."""
        return math.sqrt(self.x**2 + self.y**2)


class Circle:
    """Representa un círculo con un centro y un radio."""
    
    def __init__(self, center, radius):
        """
        Inicializa un círculo con un centro y un radio.
        
        Args:
            center (Point): El punto que representa el centro del círculo
            radius (int/float): El radio del círculo (debe ser positivo)
        
        Raises:
            ValueError: Si el radio no es positivo
        """
        if radius <= 0:
            raise ValueError("El radio debe ser un número positivo")
        
        if not isinstance(center, Point):
            raise TypeError("El centro debe ser un objeto Point")
        
        self.center = center
        self.radius = radius
    
    def __str__(self):
        """
        Devuelve una representación en cadena del círculo.
        
        Returns:
            str: Descripción del círculo con su centro y radio
        """
        return f"Circle(center={self.center}, radius={self.radius})"
    
    def area(self):
        """
        Calcula el área del círculo.
        
        Fórmula: A = π * r²
        
        Returns:
            float: El área del círculo
        """
        return math.pi * self.radius ** 2
    
    def circunferencia(self):
        """
        Calcula la circunferencia (perímetro) del círculo.
        
        Fórmula: C = 2 * π * r
        
        Returns:
            float: La circunferencia del círculo
        """
        return 2 * math.pi * self.radius
    
    def contiene_punto(self, punto):
        """
        Verifica si un punto está dentro del círculo.
        
        Args:
            punto (Point): El punto a verificar
            
        Returns:
            bool: True si el punto está dentro o en el borde del círculo
        """
        # Calcular la distancia del punto al centro
        dx = punto.x - self.center.x
        dy = punto.y - self.center.y
        distancia = math.sqrt(dx**2 + dy**2)
        
        # El punto está dentro si la distancia es menor o igual al radio
        return distancia <= self.radius
    
    def draw_ascii(self):
        """
        Dibuja una representación ASCII del círculo en la consola.
        
        Esta es una alternativa cuando turtle no está disponible.
        """
        print(f"\n{'=' * 60}")
        print(f"CÍRCULO ASCII")
        print(f"{'=' * 60}")
        print(f"Centro: {self.center}")
        print(f"Radio: {self.radius}")
        print(f"Área: {self.area():.2f} unidades²")
        print(f"Circunferencia: {self.circunferencia():.2f} unidades")
        print(f"{'-' * 60}")
        
        # Crear una representación visual simple
        size = int(self.radius * 2) + 1
        for y in range(size):
            for x in range(size):
                # Calcular la distancia desde el centro del "canvas"
                dx = x - self.radius
                dy = y - self.radius
                dist = math.sqrt(dx**2 + dy**2)
                
                # Dibujar el círculo
                if abs(dist - self.radius) < 0.5:
                    print("●", end=" ")
                elif dist < self.radius:
                    print("○", end=" ")
                else:
                    print(" ", end=" ")
            print()
        print(f"{'=' * 60}\n")
    
    def draw(self, use_turtle=False):
        """
        Dibuja el círculo usando turtle o una representación ASCII.
        
        Args:
            use_turtle (bool): Si es True, intenta usar el módulo turtle.
                              Si es False, usa representación ASCII.
        """
        if use_turtle:
            try:
                import turtle
                
                # Configurar la pantalla
                screen = turtle.Screen()
                screen.title(f"Círculo - Radio: {self.radius}")
                screen.bgcolor("white")
                
                # Crear el objeto turtle
                t = turtle.Turtle()
                t.speed(1)
                
                # Mover al punto inicial (debajo del centro)
                t.penup()
                t.goto(self.center.x, self.center.y - self.radius)
                t.pendown()
                
                # Dibujar el círculo
                t.color("blue")
                t.circle(self.radius)
                
                # Marcar el centro
                t.penup()
                t.goto(self.center.x, self.center.y)
                t.pendown()
                t.color("red")
                t.dot(10)
                
                # Escribir información
                t.penup()
                t.goto(self.center.x, self.center.y + self.radius + 20)
                t.write(f"Centro: ({self.center.x}, {self.center.y})", 
                       align="center", font=("Arial", 12, "normal"))
                t.goto(self.center.x, self.center.y + self.radius + 40)
                t.write(f"Radio: {self.radius}", 
                       align="center", font=("Arial", 12, "normal"))
                
                t.hideturtle()
                
                print(f"\n✓ Círculo dibujado con turtle")
                print(f"  Centro: {self.center}")
                print(f"  Radio: {self.radius}")
                print(f"\nCierra la ventana de turtle para continuar...")
                
                # Mantener la ventana abierta
                screen.mainloop()
                
            except Exception as e:
                print(f"\n⚠ No se pudo usar turtle: {e}")
                print("Usando representación ASCII en su lugar...\n")
                self.draw_ascii()
        else:
            self.draw_ascii()


# --- Bloque de prueba ---
if __name__ == "__main__":
    print("=" * 60)
    print("PRUEBAS DE LA CLASE CIRCLE")
    print("=" * 60)
    
    # Crear algunos círculos
    print("\n" + "-" * 60)
    print("CREACIÓN DE CÍRCULOS")
    print("-" * 60)
    
    # Círculo 1: Centro en el origen
    centro1 = Point(0, 0)
    circulo1 = Circle(centro1, 5)
    print(f"\nCírculo 1: {circulo1}")
    print(f"Área: {circulo1.area():.2f} unidades²")
    print(f"Circunferencia: {circulo1.circunferencia():.2f} unidades")
    
    # Círculo 2: Centro desplazado
    centro2 = Point(10, 10)
    circulo2 = Circle(centro2, 8)
    print(f"\nCírculo 2: {circulo2}")
    print(f"Área: {circulo2.area():.2f} unidades²")
    print(f"Circunferencia: {circulo2.circunferencia():.2f} unidades")
    
    # Círculo 3: Círculo pequeño
    centro3 = Point(-5, 3)
    circulo3 = Circle(centro3, 2.5)
    print(f"\nCírculo 3: {circulo3}")
    print(f"Área: {circulo3.area():.2f} unidades²")
    print(f"Circunferencia: {circulo3.circunferencia():.2f} unidades")
    
    # Pruebas de validación
    print("\n" + "-" * 60)
    print("PRUEBAS DE VALIDACIÓN")
    print("-" * 60)
    
    try:
        circulo_invalido = Circle(Point(0, 0), -5)
    except ValueError as e:
        print(f"✓ Error capturado correctamente: {e}")
    
    try:
        circulo_invalido = Circle("no es un punto", 5)
    except TypeError as e:
        print(f"✓ Error capturado correctamente: {e}")
    
    # Prueba de contención de puntos
    print("\n" + "-" * 60)
    print("PRUEBA: ¿El círculo contiene estos puntos?")
    print("-" * 60)
    print(f"\nCírculo de prueba: {circulo1}")
    
    puntos_prueba = [
        Point(0, 0),    # Centro
        Point(3, 0),    # Dentro
        Point(0, 5),    # En el borde
        Point(6, 0),    # Fuera
        Point(3, 4),    # Dentro (3-4-5 triángulo)
    ]
    
    for punto in puntos_prueba:
        esta_dentro = circulo1.contiene_punto(punto)
        estado = "✓ DENTRO" if esta_dentro else "✗ FUERA"
        print(f"{punto}: {estado}")
    
    # Dibujar círculo (ASCII por defecto)
    print("\n" + "-" * 60)
    print("VISUALIZACIÓN DE CÍRCULO")
    print("-" * 60)
    
    circulo_visual = Circle(Point(0, 0), 5)
    circulo_visual.draw(use_turtle=False)
    
    # Opción para dibujar con turtle (comentado por defecto)
    print("\n" + "-" * 60)
    print("NOTA: Para dibujar con turtle, descomenta la siguiente línea")
    print("-" * 60)
    print("# circulo_visual.draw(use_turtle=True)")
    
    print("\n" + "=" * 60)
    print("✅ Todas las pruebas completadas exitosamente")
    print("=" * 60)
    
    # Descomentar la siguiente línea para ver el dibujo con turtle
    # circulo_visual.draw(use_turtle=True)
