# Fundamentos de Programación (213022) - UNAD
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción en el menú de un restaurante


# ---------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------
DESCUENTO = 0.15              # 15 % de descuento
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 20000         # pesos COP

# Índices de las columnas de la matriz
COL_NOMBRE = 0
COL_CATEGORIA = 1
COL_PRECIO = 2


# ---------------------------------------------------------------
# MÓDULO (FUNCIÓN) PRINCIPAL
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Aplica 15 % de descuento si la categoría es la objetivo
    y el precio base supera el umbral; si no, deja el precio base."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)
    return precio_base


def mostrar_menu(matriz):
    """Recorre la matriz y muestra nombre, precio base y precio final."""
    print("=" * 62)
    print("                 MENÚ CON PROMOCIÓN")
    print(f"  Descuento {int(DESCUENTO * 100)} % en '{CATEGORIA_OBJETIVO}' "
          f"con precio base > ${UMBRAL_PRECIO:,}")
    print("=" * 62)
    print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 62)
    for producto in matriz:
        precio_final = calcular_precio_final(producto[COL_CATEGORIA],
                                             producto[COL_PRECIO])
        print(f"{producto[COL_NOMBRE]:<24}"
              f"{'$' + format(producto[COL_PRECIO], ',.0f'):>14}"
              f"{'$' + format(precio_final, ',.0f'):>16}")
    print("=" * 62)


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Bandeja paisa",      "Platos fuertes", 32000],   # descuento
        ["Sancocho de gallina", "Platos fuertes", 28000],  # descuento
        ["Arroz con pollo",    "Platos fuertes", 18000],   # no supera umbral
        ["Ensalada de la casa", "Entradas",      15000],   # otra categoría
        ["Limonada de coco",   "Bebidas",         9000],   # otra categoría
        ["Tres leches",        "Postres",        12000],   # otra categoría
        ["Churrasco",          "Platos fuertes", 45000],   # descuento
    ]
    mostrar_menu(menu)


if __name__ == "__main__":
    main()
