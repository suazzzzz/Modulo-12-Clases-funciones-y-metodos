# Calculadora de Precio y Nutrición de Menú

## Descripción del programa

Este proyecto es una **calculadora de costos y nutrición para platillos de un menú**, pensada para uso en cocina profesional o food service.

El sistema:

- Lee una base de ingredientes desde una base de datos SQLite (`ingredientes.db`), con:
  - precio por paquete
  - cantidad por paquete
  - unidad (g, ml, unidad, etc.)
  - calorías
  - proteína
  - carbohidratos
  - grasas
  - sodio
- Permite crear platillos (recetas) a partir de esos ingredientes.
- Calcula:
  - costo total de la receta
  - costo por ración
  - margen bruto por ración
  - porcentaje de margen
  - precio objetivo de venta según un **% de food cost**
- Calcula también la **información nutrimental por ración**:
  - calorías
  - proteína
  - carbohidratos
  - grasas
  - sodio
- Muestra una **barra nutrimental** visual usando caracteres en la consola.
- Guarda los platillos creados en la misma base de datos (`platos` y `platos_ingredientes`).

---

## Instrucciones de uso

### Requisitos

- Python 3.10 o superior
- Biblioteca estándar de Python (`sqlite3`, `re`)

### Instalación y primer uso

1. **Clonar o descargar el repositorio**

2. **Crear la base de datos inicial**

   Antes de usar el programa principal, debes crear la base de datos con ingredientes:

   ```bash
   python crear_bd.py
   ```

   Esto creará el archivo `ingredientes.db` con 30 ingredientes de ejemplo y las tablas necesarias.

3. **Ejecutar el programa principal**

   ```bash
   python Final_project.py
   ```

---

## Funcionalidades del menú

### 1. Ver ingredientes disponibles
Lista todos los ingredientes en la base de datos con su información de costo.

### 2. Crear nuevo plato de menú
Permite crear una receta nueva:
- Ingresar nombre del plato
- Especificar número de raciones
- Definir precio de venta actual
- Agregar ingredientes con sus cantidades

**Los platos se guardan automáticamente en la base de datos.**

### 3. Ver platos creados
Muestra todos los platos guardados en la base de datos.

### 4. Analizar costos y nutrición de un plato
Proporciona un análisis completo de un plato:
- Desglose de ingredientes y costos
- Costo total de la receta
- Costo por ración
- Margen bruto actual
- Precio objetivo según % de food cost
- Información nutrimental por ración con barras visuales

### 5. Buscar plato por texto
Búsqueda simple en los nombres de platos.

### 6. Filtrar platos por expresión regular (regex)
Búsqueda avanzada usando patrones regex.

Ejemplos:
- `^P` → platos que comienzan con P
- `pollo` → platos que contienen "pollo"
- `(pasta|arroz)` → platos con pasta o arroz

---

## Estructura de archivos

```
Final_Project_CS1400/
├── crear_bd.py           # Script para inicializar la base de datos
├── Final_project.py      # Programa principal
├── README.md             # Este archivo
├── Pseudocodigo_Final_Project  # Diagrama de flujo del programa
└── ingredientes.db       # Base de datos SQLite (generada al ejecutar crear_bd.py)
```

---

## Base de datos

### Tabla `ingredientes`
- `id`: ID único
- `nombre`: Nombre del ingrediente
- `cantidad_paquete`: Cantidad del paquete
- `unidad`: Unidad de medida (g, ml, unidad)
- `precio_paquete`: Precio del paquete completo
- `calorias`, `proteina`, `carbohidratos`, `grasas`, `sodio`: Información nutrimental

### Tabla `platos`
- `id`: ID único
- `nombre`: Nombre del plato
- `raciones`: Número de raciones
- `precio_menu_actual`: Precio de venta por ración

### Tabla `platos_ingredientes`
- `id`: ID único
- `plato_id`: Referencia al plato
- `ingrediente_nombre`: Nombre del ingrediente usado
- `cantidad_usada`: Cantidad del ingrediente en la receta

---

## Ejemplo de uso

1. **Crear un nuevo plato: "Pasta Alfredo"**
   - Raciones: 4
   - Precio de venta: $85.00
   - Ingredientes:
     - Pasta seca: 400 g
     - Crema para cocinar: 300 ml
     - Queso cheddar: 100 g
     - Mantequilla: 30 g
     - Ajo: 10 g

2. **Analizar el plato**
   - Ver costo total de la receta
   - Ver costo por ración
   - Calcular precio objetivo para un food cost del 30%
   - Ver información nutrimental por ración

---

## Conceptos de gastronomía

### Food Cost
Porcentaje del costo de ingredientes respecto al precio de venta:
```
Food Cost % = (Costo de ingredientes / Precio de venta) × 100
```

Un food cost típico en restaurantes es 28-35%.

### Precio objetivo
Precio de venta sugerido según el food cost deseado:
```
Precio objetivo = Costo por ración / (Food Cost % / 100)
```

---

## Personalización

Para agregar más ingredientes:

1. Modificar el archivo `crear_bd.py`
2. Agregar ingredientes en la lista `ingredientes`
3. Ejecutar nuevamente: `python crear_bd.py`

---

## Autor
Proyecto Final CS1400 - Programación en Python

## Licencia
Uso educativo
