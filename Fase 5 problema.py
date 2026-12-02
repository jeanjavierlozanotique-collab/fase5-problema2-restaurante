
# PROBLEMA 2 - SISTEMA DE PROMOCIONES DE UN RESTAURANTE

# Matriz con los productos del restaurante
productos = [
    ["Hamburguesa especial", "Platos principales", 35000],
    ["Pizza familiar", "Platos principales", 45000],
    ["Lasaña", "Platos principales", 28000],
    ["Ensalada César", "Entradas", 18000],
    ["Papas fritas", "Acompañamientos", 12000],
    ["Limonada natural", "Bebidas", 8000],
    ["Costillas BBQ", "Platos principales", 42000],
    ["Brownie", "Postres", 10000]
]

# Condiciones de la promoción
categoria_objetivo = "Platos principales"
umbral = 30000
descuento = 0.15

# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final

# Mostrar el informe de los productos
print("==============================================")
print("       MENU Y PROMOCIONES DEL RESTAURANTE")
print("==============================================")
print("Categoria con descuento:", categoria_objetivo)
print("Umbral de precio: $", format(umbral, ","))
print("Descuento aplicado: 15%")
print("----------------------------------------------")

# Recorrer la matriz de productos
for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("\nProducto:", nombre)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(precio_final, ","))
    
    if precio_final < precio_base:
        print("Promocion: Descuento aplicado")
    else:
        print("Promocion: Sin descuento")

print("\n==============================================")
print("       FIN DEL INFORME")

input("\nPresione ENTER para cerrar el programa...")
print("==============================================")
