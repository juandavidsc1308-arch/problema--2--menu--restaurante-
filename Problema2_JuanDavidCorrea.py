# PROBLEMA 2: GESTION DE MENU DE UN RESTAURANTE

# 1. Crear la matriz con los productos del restaurante
# Formato: [Nombre del producto, Categoria, Precio base]

menu = [
    ["Hamburguesa", "Platos principales", 25000],
    ["Pizza", "Platos principales", 30000],
    ["Ensalada", "Entradas", 15000],
    ["Limonada", "Bebidas", 8000],
    ["Pasta", "Platos principales", 18000],
    ["Pollo a la plancha", "Platos principales", 28000]
]

# 2. Definir las condiciones de la promocion
categoria_objetivo = "Platos principales"
umbral = 20000
descuento = 0.15


# 3. Crear una funcion para calcular el precio final
def calcular_precio_final(producto):

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Verificar si el producto cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# 4. Mostrar los resultados
print("========= MENU DEL RESTAURANTE =========")

for producto in menu:

    nombre = producto[0]
    precio_base = producto[2]

    precio_final = calcular_precio_final(producto)

    print("----------------------------------------")
    print("Producto:", nombre)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(precio_final, ",.0f"))

print("----------------------------------------")