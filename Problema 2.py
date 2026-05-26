print("RESTAURANTE UNAD")

menu = [
    ("Pasta a la bolognesa", "Ejecutivo", 15000),
    ("Pollo a la plancha", "Ejecutivo", 12000),
    ("Ensalada César", "Gourmet", 10000),
    ("Hamburguesa con papas", "Fast Food", 18000),
    ("Sopa de verduras", "Gourmet", 8000),
    ("Pizza Margarita", "Fast Food", 20000),
    ("Lasaña de carne", "Fast Food", 17000),
    ("Tacos al pastor", "Fast Food", 14000),
]    

def calcular_precio_final(producto, categoria_producto, umbral):
    nombre, categoria, precio = producto
    if categoria == categoria_producto and precio > umbral:
        descuento = precio * 0.15
        return precio - descuento
    return precio

categoria_promocion = "Ejecutivo"
umbral_descuento = 15000

print("\nMenú disponible en este momento:")
for i, producto in enumerate(menu, start=1):
    nombre, categoria, precio = producto
    print(f"{i}. {nombre} - {categoria} - ${precio:,.0f}")

opcion = input("\nSeleccione el número del plato que desea ordenar: ")

if opcion.isdigit() and 1 <= int(opcion) <= len(menu):
    indice = int(opcion) - 1
    producto_seleccionado = menu[indice]

    nombre_prod, categoria_prod, precio_unitario = producto_seleccionado
    cantidad = int(input(f"¿Cuántas unidades de '{nombre_prod}' desea ordenar?: "))

    precio_final = calcular_precio_final(producto_seleccionado, categoria_promocion, umbral_descuento)
    subtotal_base = precio_unitario * cantidad
    total = precio_final * cantidad 

    if precio_final < precio_unitario:
        ahorro = (precio_unitario - precio_final) * cantidad
        print(f"\n¡Felicidades!, has obtenido un 15% de descuento por tu compra")
        print(f"\n Ahorro total: ${ahorro:,.0f}")
    else:
        print("\nNo aplica descuento. (Platos ejecutivos mayores a $15.000 reciben 15% off)")

    print("\n" + "-" * 35)
    print(f"RESUMEN DE ORDEN:")
    print("-" * 35)
    print(f"Producto: {nombre_prod}")
    print(f"Categoría: {categoria_prod}")
    print(f"Cantidad: {cantidad}")
    print(f"Precio unitario: ${precio_unitario:,.0f}")
    print(f"Total a pagar: ${total:,.0f}")
    print("-" * 35)
else:
    print(f"Error: Opción no válida. Por favor, reinicie el programa y elija un número del 1 al {len(menu)}.")