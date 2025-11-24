"""
Script de demostración del programa Final_project.py

Este script muestra cómo crear y analizar platos de manera programática.
"""

import sqlite3
from Final_project import (
    Ingrediente, Plato,
    cargar_ingredientes_desde_sqlite,
    guardar_plato,
    cargar_platos_desde_sqlite
)


def demo_crear_platos():
    """
    Crea algunos platos de ejemplo para demostrar el sistema.
    """
    RUTA_DB = "ingredientes.db"
    
    # Cargar ingredientes
    print("Cargando ingredientes...")
    ingredientes = cargar_ingredientes_desde_sqlite(RUTA_DB)
    ingredientes_dict = {ing.nombre: ing for ing in ingredientes}
    
    print(f"✓ {len(ingredientes)} ingredientes cargados\n")
    
    # Crear algunos platos de ejemplo
    platos_ejemplo = []
    
    # === PLATO 1: PASTA ALFREDO ===
    print("Creando plato: Pasta Alfredo")
    pasta_alfredo = Plato("Pasta Alfredo", 4, 85.00)
    pasta_alfredo.agregar_ingrediente(ingredientes_dict["Pasta seca"], 400)
    pasta_alfredo.agregar_ingrediente(ingredientes_dict["Crema para cocinar"], 300)
    pasta_alfredo.agregar_ingrediente(ingredientes_dict["Queso cheddar"], 100)
    pasta_alfredo.agregar_ingrediente(ingredientes_dict["Mantequilla"], 30)
    pasta_alfredo.agregar_ingrediente(ingredientes_dict["Ajo"], 10)
    guardar_plato(pasta_alfredo, ingredientes, RUTA_DB)
    platos_ejemplo.append(pasta_alfredo)
    
    # === PLATO 2: POLLO A LA PLANCHA ===
    print("Creando plato: Pollo a la plancha con verduras")
    pollo_plancha = Plato("Pollo a la plancha con verduras", 2, 120.00)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Pechuga de pollo"], 400)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Aceite de oliva"], 20)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Zanahoria"], 150)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Papa"], 200)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Ajo"], 5)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Sal"], 2)
    pollo_plancha.agregar_ingrediente(ingredientes_dict["Pimienta negra"], 1)
    guardar_plato(pollo_plancha, ingredientes, RUTA_DB)
    platos_ejemplo.append(pollo_plancha)
    
    # === PLATO 3: ENSALADA FRESCA ===
    print("Creando plato: Ensalada fresca")
    ensalada = Plato("Ensalada fresca", 4, 60.00)
    ensalada.agregar_ingrediente(ingredientes_dict["Lechuga"], 200)
    ensalada.agregar_ingrediente(ingredientes_dict["Tomate"], 150)
    ensalada.agregar_ingrediente(ingredientes_dict["Cebolla"], 50)
    ensalada.agregar_ingrediente(ingredientes_dict["Zanahoria"], 100)
    ensalada.agregar_ingrediente(ingredientes_dict["Aceite de oliva"], 30)
    ensalada.agregar_ingrediente(ingredientes_dict["Limón"], 30)
    guardar_plato(ensalada, ingredientes, RUTA_DB)
    platos_ejemplo.append(ensalada)
    
    # === PLATO 4: ARROZ CON FRIJOLES ===
    print("Creando plato: Arroz con frijoles")
    arroz_frijoles = Plato("Arroz con frijoles", 6, 45.00)
    arroz_frijoles.agregar_ingrediente(ingredientes_dict["Arroz blanco"], 300)
    arroz_frijoles.agregar_ingrediente(ingredientes_dict["Frijoles negros secos"], 200)
    arroz_frijoles.agregar_ingrediente(ingredientes_dict["Cebolla"], 100)
    arroz_frijoles.agregar_ingrediente(ingredientes_dict["Ajo"], 10)
    arroz_frijoles.agregar_ingrediente(ingredientes_dict["Aceite de oliva"], 20)
    arroz_frijoles.agregar_ingrediente(ingredientes_dict["Sal"], 3)
    guardar_plato(arroz_frijoles, ingredientes, RUTA_DB)
    platos_ejemplo.append(arroz_frijoles)
    
    print("\n" + "="*60)
    print("RESUMEN DE PLATOS CREADOS")
    print("="*60)
    
    for plato in platos_ejemplo:
        print(f"\n{plato.nombre}")
        print(f"  Raciones: {plato.raciones}")
        print(f"  Precio de venta: ${plato.precio_menu_actual:.2f}")
        print(f"  Costo total: ${plato.costo_total_receta():.2f}")
        print(f"  Costo por ración: ${plato.costo_por_racion():.2f}")
        
        margen = plato.margen_bruto_actual_por_racion()
        margen_pct = plato.margen_bruto_porcentaje() * 100
        print(f"  Margen bruto: ${margen:.2f} ({margen_pct:.1f}%)")
        
        nutri = plato.nutricion_por_racion()
        print(f"  Calorías por ración: {nutri['calorias']:.0f} kcal")
        print(f"  Proteína: {nutri['proteina']:.1f}g | Carbohidratos: {nutri['carbohidratos']:.1f}g | Grasas: {nutri['grasas']:.1f}g")


def verificar_platos_guardados():
    """
    Verifica que los platos se hayan guardado correctamente.
    """
    RUTA_DB = "ingredientes.db"
    
    print("\n" + "="*60)
    print("VERIFICANDO PLATOS GUARDADOS EN LA BASE DE DATOS")
    print("="*60 + "\n")
    
    ingredientes = cargar_ingredientes_desde_sqlite(RUTA_DB)
    platos = cargar_platos_desde_sqlite(RUTA_DB, ingredientes)
    
    print(f"Total de platos en la base de datos: {len(platos)}\n")
    
    for idx, plato in enumerate(platos, 1):
        print(f"{idx}. {plato.nombre}")
        print(f"   Ingredientes: {len(plato.ingredientes_usados)}")
        print(f"   Precio: ${plato.precio_menu_actual:.2f}")
        print()


if __name__ == "__main__":
    print("="*60)
    print("DEMO - CALCULADORA DE PRECIO Y NUTRICIÓN DE MENÚ")
    print("="*60 + "\n")
    
    # Crear platos de ejemplo
    demo_crear_platos()
    
    # Verificar que se guardaron
    verificar_platos_guardados()
    
    print("\n✓ Demo completada.")
    print("Ahora puedes ejecutar: python Final_project.py")
