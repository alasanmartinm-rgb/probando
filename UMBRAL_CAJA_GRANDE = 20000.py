UMBRAL_CAJA_GRANDE = 20000.0


def mostrar_menu():
    print("========== MENÚ PRINCIPAL - LA CASA MIGA ==========")
    print("1. Registrar pedido")
    print("2. Buscar pedido")
    print("3. Eliminar pedido")
    print("4. Actualizar tipo de caja")
    print("5. Mostrar pedidos")
    print("6. Salir")
    print("====================================================")


def leer_opcion():
    numero = 0
    while numero < 1 or numero > 6:
        try:
            numero = int(input("Elige una opción: "))
            if numero < 1 or numero > 6:
                print("Opción no válida. Elige un número entre 1 y 6.")
        except ValueError:
            print("Entrada inválida. Ingresa un número entero.")
    return numero


def validar_producto(producto):
    if producto.strip() != "":
        return True
    else:
        return False


def validar_cantidad(cantidad):
    if cantidad > 0:
        return True
    else:
        return False


def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False


def registrar_pedido(pedidos):
    producto = input("Producto: ").strip()
    if not validar_producto(producto):
        print("Producto inválido: debe tener al menos un carácter sin contar espacios.")
        return

    try:
        cantidad = int(input("Cantidad: "))
    except ValueError:
        print("Cantidad inválida: ingresa un número entero.")
        return
    if not validar_cantidad(cantidad):
        print("Cantidad inválida: debe ser mayor que cero.")
        return

    try:
        precio = float(input("Precio unitario: "))
    except ValueError:
        print("Precio inválido: ingresa un valor numérico.")
        return
    if not validar_precio(precio):
        print("Precio inválido: debe ser mayor que cero.")
        return

    pedido = {
        "producto": producto,
        "cantidad": cantidad,
        "precio": precio,
        "caja_grande": False,
    }
    pedidos.append(pedido)
    print("Pedido registrado correctamente.")


def buscar_pedido(pedidos, producto):
    producto_limpio = producto.strip()
    for posicion in range(len(pedidos)):
        if pedidos[posicion]["producto"].strip() == producto_limpio:
            return posicion
    return -1


def calcular_subtotal(pedido):
    return pedido["cantidad"] * pedido["precio"]


def actualizar_cajas(pedidos):
    for pedido in pedidos:
        subtotal = calcular_subtotal(pedido)
        if subtotal >= UMBRAL_CAJA_GRANDE:
            pedido["caja_grande"] = True
        else:
            pedido["caja_grande"] = False


def mostrar_pedidos(pedidos):
    actualizar_cajas(pedidos)
    if len(pedidos) == 0:
        print("No hay pedidos registrados")
        return

    print("=== LISTADO DE PEDIDOS ===")
    for pedido in pedidos:
        subtotal = calcular_subtotal(pedido)
        tipo_caja = "CAJA GRANDE" if pedido["caja_grande"] else "CAJA ESTÁNDAR"
        print(f"Producto: {pedido['producto']}")
        print(f"Cantidad: {pedido['cantidad']}")
        print(f"Precio: ${pedido['precio']:.0f}")
        print(f"Subtotal: ${subtotal:.0f}")
        print(f"Tipo de caja: {tipo_caja}")
        print("*" * 45)


def main():
    pedidos = []
    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            registrar_pedido(pedidos)
        elif opcion == 2:
            producto = input("Producto a buscar: ")
            posicion = buscar_pedido(pedidos, producto)
            if posicion == -1:
                print("El pedido no existe.")
            else:
                pedido = pedidos[posicion]
                print(f"Índice: {posicion}")
                print(f"producto: {pedido['producto']}")
                print(f"cantidad: {pedido['cantidad']}")
                print(f"precio: {pedido['precio']}")
                print(f"caja_grande: {pedido['caja_grande']}")
        elif opcion == 3:
            producto = input("Producto a eliminar: ")
            posicion = buscar_pedido(pedidos, producto)
            if posicion == -1:
                print("El producto no tiene un pedido registrado.")
            else:
                pedidos.pop(posicion)
                print("Pedido eliminado correctamente.")
        elif opcion == 4:
            actualizar_cajas(pedidos)
            print("Tipos de caja actualizados.")
        elif opcion == 5:
            mostrar_pedidos(pedidos)

    print("Gracias por usar el registro de pedidos")


if __name__ == "__main__":
    main()