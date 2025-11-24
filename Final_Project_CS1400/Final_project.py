import sqlite3
import re


# ================== MODELOS ================== #

class Ingrediente:
    """
    Representa un ingrediente que se compra por paquete.
    Incluye información de costo y nutrimental.
    """

    def __init__(
        self,
        nombre: str,
        cantidad_paquete: float,
        unidad: str,
        precio_paquete: float,
        calorias: float,
        proteina: float,
        carbohidratos: float,
        grasas: float,
        sodio: float,
    ):
        self.nombre = nombre
        self.cantidad_paquete = cantidad_paquete  # p. ej. 1000 g, 12 unidad, 500 g
        self.unidad = unidad                      # g, ml, unidad, etc.
        self.precio_paquete = precio_paquete

        # Datos nutrimentales (normalmente por 100 g / 100 ml o por unidad)
        self.calorias = calorias
        self.proteina = proteina
        self.carbohidratos = carbohidratos
        self.grasas = grasas
        self.sodio = sodio

    def costo_unitario(self) -> float:
        """
        Costo por unidad de medida (por g, ml o unidad),
        en la misma unidad que cantidad_paquete.
        """
        if self.cantidad_paquete <= 0:
            return 0.0
        return self.precio_paquete / self.cantidad_paquete

    def __str__(self) -> str:
        return (
            f"{self.nombre} | Paquete: {self.cantidad_paquete} {self.unidad} "
            f"por ${self.precio_paquete:.2f} (costo unitario: ${self.costo_unitario():.4f} por {self.unidad})"
        )


class Plato:
    """
    Representa un platillo del menú armado con ingredientes.
    """

    def __init__(self, nombre: str, raciones: int, precio_menu_actual: float):
        self.nombre = nombre
        self.raciones = raciones
        self.precio_menu_actual = precio_menu_actual
        # lista de tuplas (Ingrediente, cantidad_en_receta)
        self.ingredientes_usados: list[tuple[Ingrediente, float]] = []

    def agregar_ingrediente(self, ingrediente: Ingrediente, cantidad_en_receta: float) -> None:
        """
        Agrega un ingrediente y la cantidad que se usa en la receta completa.
        La cantidad se expresa en la misma unidad que el ingrediente:
        - si el ingrediente está en g → cantidad en g
        - si está en ml          → cantidad en ml
        - si está en "unidad"    → cantidad en número de piezas
        """
        self.ingredientes_usados.append((ingrediente, cantidad_en_receta))

    # --------- COSTOS --------- #

    def costo_total_receta(self) -> float:
        """
        Suma el costo de todos los ingredientes de la receta completa.
        """
        total = 0.0
        for ingrediente, cantidad in self.ingredientes_usados:
            total += ingrediente.costo_unitario() * cantidad
        return total

    def costo_por_racion(self) -> float:
        """
        Costo por ración = costo total de la receta / raciones.
        """
        if self.raciones <= 0:
            return 0.0
        return self.costo_total_receta() / self.raciones

    def precio_objetivo(self, porcentaje_food_cost_objetivo: float) -> float:
        """
        Calcula el precio de venta sugerido según un % de food cost (en decimal).
        Ejemplo: 30% → 0.30
        """
        if porcentaje_food_cost_objetivo <= 0:
            return 0.0
        return self.costo_por_racion() / porcentaje_food_cost_objetivo

    def margen_bruto_actual_por_racion(self) -> float:
        """
        Margen bruto por ración = precio de venta - costo por ración.
        """
        return self.precio_menu_actual - self.costo_por_racion()

    def margen_bruto_porcentaje(self) -> float:
        """
        Margen bruto % respecto al precio de venta.
        """
        if self.precio_menu_actual <= 0:
            return 0.0
        return self.margen_bruto_actual_por_racion() / self.precio_menu_actual

    # --------- NUTRICIÓN --------- #

    def nutricion_total(self) -> dict:
        """
        Calcula la información nutrimental total de la receta completa.
        Suposición:
        - Si el ingrediente está en g o ml → los datos son por 100 g/ml.
          Entonces usamos: factor = cantidad_en_receta / 100.
        - Si el ingrediente está en "unidad" → los datos son por pieza.
          Entonces: factor = cantidad_en_receta (número de piezas).
        """
        total = {
            "calorias": 0.0,
            "proteina": 0.0,
            "carbohidratos": 0.0,
            "grasas": 0.0,
            "sodio": 0.0,
        }

        for ingrediente, cantidad in self.ingredientes_usados:
            unidad = ingrediente.unidad.lower().strip()
            if unidad in ("g", "gramo", "gramos", "ml", "mililitro", "mililitros"):
                factor = cantidad / 100.0
            else:
                # asumimos que los datos son por unidad/pieza
                factor = cantidad

            total["calorias"]      += ingrediente.calorias * factor
            total["proteina"]      += ingrediente.proteina * factor
            total["carbohidratos"] += ingrediente.carbohidratos * factor
            total["grasas"]        += ingrediente.grasas * factor
            total["sodio"]         += ingrediente.sodio * factor

        return total

    def nutricion_por_racion(self) -> dict:
        """
        Información nutrimental por ración.
        """
        total = self.nutricion_total()
        if self.raciones <= 0:
            return {k: 0.0 for k in total}
        return {k: v / self.raciones for k, v in total.items()}

    def __str__(self) -> str:
        return (
            f"{self.nombre} | Raciones: {self.raciones} | "
            f"Precio menú: ${self.precio_menu_actual:.2f}"
        )


# ================== UTILIDADES ================== #

def barra(valor: float, maximo: float) -> str:
    """
    Crea una barrita de texto proporcional a 'valor' respecto a 'maximo'.
    Largo fijo de 20 caracteres.
    """
    if maximo <= 0:
        maximo = 1
    proporcion = max(0.0, min(valor / maximo, 1.0))
    lleno = int(proporcion * 20)
    return "█" * lleno + "░" * (20 - lleno)


# ================== ACCESO A DATOS (SQLite) ================== #

def cargar_ingredientes_desde_sqlite(ruta_db: str) -> list[Ingrediente]:
    """
    Carga los ingredientes desde la base SQLite (tabla 'ingredientes').
    """
    conn = sqlite3.connect(ruta_db)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT nombre, cantidad_paquete, unidad, precio_paquete,
               calorias, proteina, carbohidratos, grasas, sodio
        FROM ingredientes
        """
    )

    ingredientes: list[Ingrediente] = []

    for (
        nombre,
        cantidad_paquete,
        unidad,
        precio_paquete,
        calorias,
        proteina,
        carbohidratos,
        grasas,
        sodio,
    ) in cursor.fetchall():
        ing = Ingrediente(
            nombre=nombre,
            cantidad_paquete=float(cantidad_paquete),
            unidad=unidad,
            precio_paquete=float(precio_paquete),
            calorias=float(calorias),
            proteina=float(proteina),
            carbohidratos=float(carbohidratos),
            grasas=float(grasas),
            sodio=float(sodio),
        )
        ingredientes.append(ing)

    conn.close()
    return ingredientes


def guardar_plato(plato: Plato, ingredientes: list[Ingrediente], ruta_db: str) -> None:
    """
    Guarda un plato y sus ingredientes en la base de datos SQLite.
    """
    conn = sqlite3.connect(ruta_db)
    cursor = conn.cursor()

    # Insertar el plato
    cursor.execute(
        """
        INSERT INTO platos (nombre, raciones, precio_menu_actual)
        VALUES (?, ?, ?)
        """,
        (plato.nombre, plato.raciones, plato.precio_menu_actual)
    )
    
    plato_id = cursor.lastrowid

    # Insertar los ingredientes usados
    for ingrediente, cantidad in plato.ingredientes_usados:
        cursor.execute(
            """
            INSERT INTO platos_ingredientes (plato_id, ingrediente_nombre, cantidad_usada)
            VALUES (?, ?, ?)
            """,
            (plato_id, ingrediente.nombre, cantidad)
        )

    conn.commit()
    conn.close()
    print(f"✓ Plato '{plato.nombre}' guardado en la base de datos.")


def cargar_platos_desde_sqlite(ruta_db: str, ingredientes: list[Ingrediente]) -> list[Plato]:
    """
    Carga los platos guardados desde la base SQLite.
    """
    conn = sqlite3.connect(ruta_db)
    cursor = conn.cursor()

    # Crear un diccionario de ingredientes por nombre para búsqueda rápida
    ingredientes_dict = {ing.nombre: ing for ing in ingredientes}

    cursor.execute("SELECT id, nombre, raciones, precio_menu_actual FROM platos")
    platos: list[Plato] = []

    for plato_id, nombre, raciones, precio_menu_actual in cursor.fetchall():
        plato = Plato(nombre, raciones, precio_menu_actual)

        # Cargar los ingredientes del plato
        cursor.execute(
            """
            SELECT ingrediente_nombre, cantidad_usada 
            FROM platos_ingredientes 
            WHERE plato_id = ?
            """,
            (plato_id,)
        )

        for ingrediente_nombre, cantidad_usada in cursor.fetchall():
            if ingrediente_nombre in ingredientes_dict:
                plato.agregar_ingrediente(
                    ingredientes_dict[ingrediente_nombre],
                    float(cantidad_usada)
                )

        platos.append(plato)

    conn.close()
    return platos


# ================== PRESENTACIÓN ================== #

def mostrar_ingredientes(ingredientes: list[Ingrediente]) -> None:
    print("\n--- INGREDIENTES DISPONIBLES ---")
    if not ingredientes:
        print("No hay ingredientes en la base de datos.")
        return
    for idx, ing in enumerate(ingredientes, start=1):
        print(f"{idx}. {ing}")


def mostrar_platos(platos: list[Plato]) -> None:
    print("\n--- PLATOS CREADOS ---")
    if not platos:
        print("No hay platos cargados.")
        return
    for idx, plato in enumerate(platos, start=1):
        print(f"{idx}. {plato}")


# ================== OPERACIONES CON PLATOS ================== #

def seleccionar_ingrediente(ingredientes: list[Ingrediente]) -> Ingrediente | None:
    mostrar_ingredientes(ingredientes)
    if not ingredientes:
        return None
    try:
        indice = int(input("Número de ingrediente a seleccionar: "))
        if 1 <= indice <= len(ingredientes):
            return ingredientes[indice - 1]
        else:
            print("Índice fuera de rango.")
            return None
    except ValueError:
        print("Debes escribir un número entero.")
        return None


def crear_plato(platos: list[Plato], ingredientes: list[Ingrediente], ruta_db: str) -> None:
    """
    Crea un nuevo plato a partir de ingredientes de la base.
    """
    print("\n--- Crear nuevo plato de menú ---")
    nombre = input("Nombre del plato: ").strip()

    try:
        raciones = int(input("Número de raciones que salen de la receta completa: "))
    except ValueError:
        print("Valor inválido, se usará 1 ración.")
        raciones = 1

    try:
        precio_menu_actual = float(input("Precio actual de venta POR RACIÓN: "))
    except ValueError:
        print("Valor inválido, se usará $0.00.")
        precio_menu_actual = 0.0

    plato = Plato(nombre, raciones, precio_menu_actual)

    print("\nAhora agrega ingredientes a la receta.")
    print("Las cantidades deben estar en la misma unidad que el ingrediente.")
    while True:
        print("\n1. Agregar ingrediente")
        print("2. Terminar de agregar ingredientes")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            ing = seleccionar_ingrediente(ingredientes)
            if ing is None:
                continue
            print(f"Seleccionaste: {ing.nombre} (unidad: {ing.unidad})")
            try:
                cantidad = float(
                    input(f"Cantidad de '{ing.nombre}' que usas en la receta completa: ")
                )
            except ValueError:
                print("Cantidad inválida, se usará 0.")
                cantidad = 0.0
            plato.agregar_ingrediente(ing, cantidad)
            print("✓ Ingrediente agregado al plato.")
        elif opcion == "2":
            break
        else:
            print("Opción no válida.")

    if not plato.ingredientes_usados:
        print("⚠ No se agregaron ingredientes. El plato NO será guardado.")
    else:
        platos.append(plato)
        guardar_plato(plato, ingredientes, ruta_db)
        print("✓ Plato creado y guardado en la base de datos.")


def seleccionar_plato(platos: list[Plato]) -> Plato | None:
    mostrar_platos(platos)
    if not platos:
        return None
    try:
        indice = int(input("Número del plato a seleccionar: "))
        if 1 <= indice <= len(platos):
            return platos[indice - 1]
        else:
            print("Índice fuera de rango.")
            return None
    except ValueError:
        print("Debes escribir un número entero.")
        return None


def analizar_plato(plato: Plato) -> None:
    """
    Muestra análisis de COSTOS y NUTRICIÓN de un plato.
    """
    print(f"\n=== ANÁLISIS DE PLATO: {plato.nombre} ===")
    print(f"Raciones de la receta: {plato.raciones}")
    print("\nIngredientes de la receta:")

    for ingrediente, cantidad in plato.ingredientes_usados:
        costo_ing = ingrediente.costo_unitario() * cantidad
        print(
            f"- {ingrediente.nombre}: {cantidad} {ingrediente.unidad} "
            f"(costo: ${costo_ing:.2f})"
        )

    # --- Costos --- #
    costo_total = plato.costo_total_receta()
    costo_racion = plato.costo_por_racion()
    margen = plato.margen_bruto_actual_por_racion()
    margen_pct = plato.margen_bruto_porcentaje() * 100

    print(f"\n>>> COSTOS")
    print(f"Costo total de la receta: ${costo_total:.2f}")
    print(f"Costo por ración: ${costo_racion:.2f}")
    print(f"Precio actual en el menú: ${plato.precio_menu_actual:.2f}")
    print(f"Margen bruto por ración: ${margen:.2f}")
    print(f"Margen bruto %: {margen_pct:.2f}%")

    # % de food cost objetivo (aceptar 0.30 o 30)
    try:
        objetivo = float(input("\nIntroduce el % de food cost objetivo (ej. 0.30 o 30): "))
        if objetivo > 1:
            objetivo = objetivo / 100.0
    except ValueError:
        print("Valor inválido, se usará 0.30.")
        objetivo = 0.30

    precio_obj = plato.precio_objetivo(objetivo)
    print(
        f"Precio objetivo de venta para un food cost de {objetivo*100:.0f}%: "
        f"${precio_obj:.2f}"
    )

    # --- Nutrición --- #
    print("\n>>> INFORMACIÓN NUTRIMENTAL (POR RACIÓN, APROXIMADA)")
    nutri = plato.nutricion_por_racion()

    print(f"Calorías:      {nutri['calorias']:.0f} kcal   {barra(nutri['calorias'], 800)}")
    print(f"Proteína:      {nutri['proteina']:.1f} g    {barra(nutri['proteina'], 60)}")
    print(f"Carbohidratos: {nutri['carbohidratos']:.1f} g    {barra(nutri['carbohidratos'], 100)}")
    print(f"Grasas:        {nutri['grasas']:.1f} g    {barra(nutri['grasas'], 80)}")
    print(f"Sodio:         {nutri['sodio']:.0f} mg   {barra(nutri['sodio'], 2300)}")


# ================== BÚSQUEDA Y FILTRO ================== #

def buscar_platos_por_texto(platos: list[Plato], texto: str) -> list[Plato]:
    """
    Búsqueda simple en el nombre del plato.
    """
    resultados = []
    for plato in platos:
        if texto.lower() in plato.nombre.lower():
            resultados.append(plato)
    return resultados


def filtrar_platos_por_regex(platos: list[Plato], patron: str) -> list[Plato]:
    """
    Filtra platos usando una expresión regular sobre el nombre.
    Ejemplos de patrón:
      ^D  → platos que comienzan con D
      pollo  → platos que contienen 'pollo'
    """
    resultados = []
    try:
        for plato in platos:
            if re.search(patron, plato.nombre, re.IGNORECASE):
                resultados.append(plato)
    except re.error:
        print("⚠ El patrón de expresión regular no es válido.")
    return resultados


# ================== MENÚ PRINCIPAL ================== #

def mostrar_menu() -> str:
    print("\n===== CALCULADORA DE PRECIO Y NUTRICIÓN DE MENÚ =====")
    print("1. Ver ingredientes disponibles")
    print("2. Crear nuevo plato de menú")
    print("3. Ver platos creados")
    print("4. Analizar costos y nutrición de un plato")
    print("5. Buscar plato por texto")
    print("6. Filtrar platos por expresión regular (regex)")
    print("7. Salir")
    return input("Elige una opción: ")


def main():
    # Cargar ingredientes desde la base SQLite
    RUTA_DB = "ingredientes.db"
    
    try:
        ingredientes = cargar_ingredientes_desde_sqlite(RUTA_DB)
        print(f"✓ Se cargaron {len(ingredientes)} ingredientes desde la base de datos.")
    except Exception as e:
        print(f"⚠ Error al cargar ingredientes: {e}")
        print("Asegúrate de ejecutar 'python crear_bd.py' primero.")
        return

    # Cargar platos guardados desde la base de datos
    try:
        platos = cargar_platos_desde_sqlite(RUTA_DB, ingredientes)
        if platos:
            print(f"✓ Se cargaron {len(platos)} platos guardados.")
    except Exception as e:
        print(f"⚠ No se pudieron cargar platos: {e}")
        platos = []

    opcion = ""

    while opcion != "7":
        opcion = mostrar_menu()

        if opcion == "1":
            mostrar_ingredientes(ingredientes)

        elif opcion == "2":
            if not ingredientes:
                print("No hay ingredientes en la base. Verifica tu archivo ingredientes.db")
            else:
                crear_plato(platos, ingredientes, RUTA_DB)

        elif opcion == "3":
            mostrar_platos(platos)

        elif opcion == "4":
            plato = seleccionar_plato(platos)
            if plato:
                analizar_plato(plato)

        elif opcion == "5":
            texto = input("Texto a buscar en el nombre del plato: ")
            resultados = buscar_platos_por_texto(platos, texto)
            if resultados:
                print("\nResultados de la búsqueda:")
                mostrar_platos(resultados)
            else:
                print("No se encontraron platos con ese texto.")

        elif opcion == "6":
            patron = input("Patrón de expresión regular: ")
            resultados = filtrar_platos_por_regex(platos, patron)
            if resultados:
                print("\nPlatos que coinciden con el patrón:")
                mostrar_platos(resultados)
            else:
                print("No se encontraron platos con ese patrón o el patrón es inválido.")

        elif opcion == "7":
            print("Saliendo de la calculadora. ¡Hasta luego!")
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
