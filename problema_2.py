def formato_pesos(valor):
    return f"{round(valor):,}".replace(",", ".")


def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral):
    aplica_descuento = (
        categoria.strip().lower() == categoria_objetivo.strip().lower()
        and precio_base > umbral
    )
    if aplica_descuento:
        precio_final = precio_base * 0.85  # Aplica 15% de descuento
    else:
        precio_final = precio_base
    return precio_final, aplica_descuento


def mostrar_productos(menu):
    print("\n--- MENÚ DEL RESTAURANTE ---")
    for indice, producto in enumerate(menu, start=1):
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        print(
            f"{indice}. Producto: {nombre} | Categoría: {categoria} | "
            f"Precio base: {formato_pesos(precio_base)}"
        )


def elegir_productos_y_promocion(menu, categoria_objetivo, umbral):
    mostrar_productos(menu)
    seleccionados = []
    continuar = "s"

    while continuar == "s":
        try:
            eleccion = int(
                input(
                    f"\n¿Qué producto desea elegir de los {len(menu)} presentados? (1-{len(menu)}): "
                )
            )
            if 1 <= eleccion <= len(menu):
                seleccionados.append(menu[eleccion - 1])
                print(f"Agregado: {menu[eleccion - 1][0]}")
            else:
                print(f"Debe elegir un número entre 1 y {len(menu)}.")
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero.")

        while True:
            continuar = input("¿Desea elegir otro producto? (s/n): ").strip().lower()
            if continuar in ("s", "n"):
                break
            print("Entrada no válida. Solo puede presionar 's' o 'n'.")

    if not seleccionados:
        print("\nNo seleccionó ningún producto.")
        return

    print(
        f"\n=== RESUMEN DE PRODUCTOS ELEGIDOS "
        f"(15% en '{categoria_objetivo}' > {formato_pesos(umbral)}) ==="
    )
    total_final = 0.0

    for producto in seleccionados:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final, aplica_descuento = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral
        )
        total_final += precio_final

        estado_promo = "APLICA 15% DESCUENTO" if aplica_descuento else "NO APLICA DESCUENTO"
        print(
            f"- {nombre} ({categoria}) | Estado: {estado_promo} | "
            f"Precio base: {formato_pesos(precio_base)} | "
            f"Precio final: {formato_pesos(precio_final)}"
        )

    print(f"Total a pagar por los productos elegidos: {formato_pesos(total_final)}")


def mostrar_opciones():
    print("\n=== GESTIÓN DE MENÚ Y PROMOCIONES ===")
    print("1. Ver menú y elegir productos")
    print("2. Salir")


def main():
    menu = [
        ["Lasaña de carne", "Platos fuertes", 28000],
        ["Jugo de mango", "Bebidas", 7000],
        ["Salmón a la plancha", "Platos fuertes", 42000],
        ["Tiramisú", "Postres", 15000],
        ["Limonada de coco", "Bebidas", 12000],
        ["Cheesecake de frutos rojos", "Postres", 18500],
    ]

    categoria_objetivo = "Platos fuertes"
    umbral = 30000
    opcion = ""

    while opcion != "2":
        mostrar_opciones()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            elegir_productos_y_promocion(menu, categoria_objetivo, umbral)
        elif opcion == "2":
            print("Saliendo del programa. ¡Hasta pronto!")
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
