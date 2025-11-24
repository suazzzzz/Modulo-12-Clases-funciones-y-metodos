"""
Script para crear la base de datos ingredientes.db con datos de ejemplo.
Ejecuta este script antes de usar el programa principal.
"""
import sqlite3


def crear_base_datos():
    """
    Crea las tablas necesarias y las llena con ingredientes de ejemplo.
    """
    conn = sqlite3.connect("ingredientes.db")
    cursor = conn.cursor()

    # Tabla de ingredientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingredientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad_paquete REAL NOT NULL,
            unidad TEXT NOT NULL,
            precio_paquete REAL NOT NULL,
            calorias REAL NOT NULL,
            proteina REAL NOT NULL,
            carbohidratos REAL NOT NULL,
            grasas REAL NOT NULL,
            sodio REAL NOT NULL
        )
    """)

    # Tabla de platos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS platos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            raciones INTEGER NOT NULL,
            precio_menu_actual REAL NOT NULL
        )
    """)

    # Tabla de relación platos-ingredientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS platos_ingredientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plato_id INTEGER NOT NULL,
            ingrediente_nombre TEXT NOT NULL,
            cantidad_usada REAL NOT NULL,
            FOREIGN KEY (plato_id) REFERENCES platos(id)
        )
    """)

    # Verificar si ya hay ingredientes
    cursor.execute("SELECT COUNT(*) FROM ingredientes")
    if cursor.fetchone()[0] > 0:
        print("La base de datos ya contiene ingredientes.")
        respuesta = input("¿Deseas borrar todo y comenzar de nuevo? (s/n): ")
        if respuesta.lower() == "s":
            cursor.execute("DELETE FROM ingredientes")
            cursor.execute("DELETE FROM platos")
            cursor.execute("DELETE FROM platos_ingredientes")
            print("Tablas limpiadas.")
        else:
            print("Se mantendrán los datos existentes.")
            conn.close()
            return

    # Ingredientes de ejemplo (basados en datos nutrimentales reales)
    ingredientes = [
        # (nombre, cantidad_paquete, unidad, precio_paquete, calorias, proteina, carbohidratos, grasas, sodio)
        # Calorías, proteína, carbohidratos, grasas por 100g; sodio en mg por 100g

        # Granos y harinas
        ("Harina de trigo", 1000, "g", 25.00, 364, 10.3, 76.3, 1.0, 2),
        ("Arroz blanco", 1000, "g", 30.00, 365, 7.1, 79.0, 0.6, 5),
        ("Pasta seca", 500, "g", 18.00, 371, 13.0, 74.0, 1.5, 6),
        
        # Proteínas
        ("Pechuga de pollo", 1000, "g", 120.00, 165, 31.0, 0.0, 3.6, 74),
        ("Carne molida de res", 1000, "g", 150.00, 250, 26.0, 0.0, 15.0, 75),
        ("Huevo", 12, "unidad", 45.00, 155, 13.0, 1.1, 11.0, 124),  # datos por huevo
        ("Salmón", 500, "g", 180.00, 208, 20.0, 0.0, 13.0, 59),
        ("Frijoles negros secos", 500, "g", 35.00, 341, 21.6, 62.4, 1.4, 5),
        
        # Lácteos
        ("Leche entera", 1000, "ml", 28.00, 61, 3.2, 4.8, 3.3, 44),
        ("Queso cheddar", 500, "g", 95.00, 403, 24.9, 1.3, 33.1, 621),
        ("Yogurt natural", 1000, "g", 45.00, 61, 3.5, 4.7, 3.3, 46),
        ("Mantequilla", 250, "g", 65.00, 717, 0.9, 0.1, 81.1, 11),
        
        # Vegetales
        ("Tomate", 1000, "g", 20.00, 18, 0.9, 3.9, 0.2, 5),
        ("Cebolla", 1000, "g", 22.00, 40, 1.1, 9.3, 0.1, 4),
        ("Ajo", 100, "g", 15.00, 149, 6.4, 33.1, 0.5, 17),
        ("Zanahoria", 1000, "g", 18.00, 41, 0.9, 9.6, 0.2, 69),
        ("Lechuga", 500, "g", 25.00, 15, 1.4, 2.9, 0.2, 28),
        ("Espinaca", 500, "g", 35.00, 23, 2.9, 3.6, 0.4, 79),
        ("Papa", 1000, "g", 20.00, 77, 2.0, 17.0, 0.1, 6),
        
        # Frutas
        ("Manzana", 1000, "g", 40.00, 52, 0.3, 14.0, 0.2, 1),
        ("Plátano", 1000, "g", 25.00, 89, 1.1, 23.0, 0.3, 1),
        ("Limón", 1000, "g", 30.00, 29, 1.1, 9.3, 0.3, 2),
        
        # Aceites y condimentos
        ("Aceite de oliva", 1000, "ml", 120.00, 884, 0.0, 0.0, 100.0, 2),
        ("Sal", 1000, "g", 10.00, 0, 0.0, 0.0, 0.0, 38758),
        ("Azúcar", 1000, "g", 22.00, 387, 0.0, 100.0, 0.0, 1),
        ("Salsa de tomate", 500, "ml", 35.00, 29, 1.3, 6.7, 0.2, 337),
        
        # Otros
        ("Pan molido", 500, "g", 28.00, 395, 13.4, 71.6, 5.3, 732),
        ("Crema para cocinar", 500, "ml", 55.00, 195, 2.2, 3.4, 19.0, 76),
        ("Caldo de pollo (concentrado)", 250, "ml", 40.00, 15, 1.0, 1.0, 0.5, 800),
        ("Pimienta negra", 100, "g", 35.00, 251, 10.4, 64.0, 3.3, 20),
    ]

    cursor.executemany("""
        INSERT INTO ingredientes 
        (nombre, cantidad_paquete, unidad, precio_paquete, calorias, proteina, carbohidratos, grasas, sodio)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ingredientes)

    conn.commit()
    print(f"✓ Base de datos creada con {len(ingredientes)} ingredientes.")
    print("✓ Tablas 'platos' y 'platos_ingredientes' creadas.")
    print("\nYa puedes ejecutar el programa principal: python Final_project")
    
    conn.close()


if __name__ == "__main__":
    crear_base_datos()
