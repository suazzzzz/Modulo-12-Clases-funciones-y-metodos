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

- Python 3.x
- Biblioteca estándar de Python (`sqlite3`, `re`)
- Archivo de base de datos `ingredientes.db` en el mismo directorio que el script.

### Ejecución

1. Clonar o descargar el repositorio.
2. Verificar que el archivo `ingredientes.db` exista en el mismo folder que `final_project.py`.
3. En la terminal, ubicarse en la carpeta del proyecto:

   ```bash
   cd ruta/al/proyecto
