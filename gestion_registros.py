"""Juntos: w = write/escribir o escribir, r = read/leer, A = appenda/anadir.
1. Reemplazar 'Megan,38,desayuno' con su nombre, edad, y su preferencia entre desayuno almuerzo, o cena.
2. Correr este codigo en su maquina local (que no tenga errores)
3. Verificar que se crea el archivo salida.txt, en el directorio actual, con sus datos.
"""

import csv
import json

# PARTE 1: Gestión de Registros
# w Funcion para escribir en el archivo
def escribirDocumento(data):
    with open("mi_registro.txt", "w", encoding="utf-8") as fileToWriteTo:
        fileToWriteTo.write(data + "\n")


# TODO 1:
# Reemplazar 'Megan,38,desayuno' con su nombre, edad, y su preferencia entre desayuno almuerzo, o cena.
miEntrada = 'Enrique,30,almuerzo'
escribirDocumento(miEntrada)

# TODO 2:
# a Despues de verificar el documento salida.txt, agregar 3 lineas con datos de companeros. 
def agregarAlDocumento(data):
    with open("mi_registro.txt", "a") as fileToWriteTo:
        fileToWriteTo.write(data + "\n") 

agregarAlDocumento('Maria,25,desayuno')
agregarAlDocumento('Carlos,35,cena')
agregarAlDocumento('Ana,28,almuerzo')
        
# TODO 3: 
# r - Leer el documento
def leerDocumento():
    with open("mi_registro.txt", "r") as fileToReadFrom:
        contenido = fileToReadFrom.read()
        print(contenido)

print("Contenido de mi_registro.txt:")
leerDocumento()
print()

# PARTE 2: El Conversor de Datos (CSV y JSON)

# B. Leer el CSV e Imprimir solo los cantantes
print("Cantantes del archivo CSV:")
with open("informacion.csv", "r", encoding="utf-8") as archivo_csv:
    lector = csv.reader(archivo_csv)
    next(lector)  # Saltar la fila de encabezados
    for fila in lector:
        print(fila[0])  # Imprimir solo el cantante (primera columna)

print()

# C. Convertir un diccionario a JSON
nuevo_producto = {
    "ID": 104,
    "Nombre": "Webcam",
    "Precio": 45.99,
    "Stock": 50
}

# Guardar el diccionario en un archivo JSON
with open("producto_nuevo.json", "w", encoding="utf-8") as archivo_json:
    json.dump(nuevo_producto, archivo_json, indent=4)

# D. Cargar desde JSON (Deserialización)
with open("producto_nuevo.json", "r", encoding="utf-8") as archivo_json:
    data_cargada = json.load(archivo_json)

# Imprimir el Nombre y el Precio del producto cargado
print("Producto cargado desde JSON:")
print(f"Nombre: {data_cargada['Nombre']}")
print(f"Precio: {data_cargada['Precio']}")