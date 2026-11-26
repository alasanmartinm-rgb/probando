umbral_caja_grande = 20000
def mostrar_menu():
    print("1. Registrar pedido") 
    print("2. Buscar pedido")
    print("3. Eliminar pedido") 
    print("4. Actualizar tipo de caja")
    print("5. Mostrar pedidos ")
    print("6. Salir")

def leer_opcion():
    numero=0
    while numero < 1 or numero > 6:
        try:
            numero = int(input("elige una opcion:"))
            if numero < 1 or numero > 6:
                print(" opcion no valida. elige del 1 al 6")
        except ValueError:
            print("ingesa un numero entero")
    return numero

def validar_producto(producto):
    if producto.strip() != "":
        return True
    else:
        return False

def validar_cantidad(cantidad):
    if cantidad >0:
        return True
    else:
        return False

def validar_precio(precio):
    if precio >0:
        return True
    else:
        return False


def registrar_pedido(pedidos):
    producto = input("ingrese el pedido: ")
    if not validar_producto(producto):
        print("pedido invalido, no puede estar vacio")
        return

    try:
        cantidad= int(input("ingrese la cantidad. "))
    except ValueError:
        print("ingrese un numero entero")
        return

    if not validar_cantidad(cantidad):
        print("cantidad invalida, debe ser un numero entero mayor a 0")
        return
    try:
        precio=float(input("ingrese el precio "))
    except ValueError:
        print("ingrese un valor numerico")

    pedido ={
        "producto": producto,
        "cantidad": cantidad,
        "precio": precio,
        "caja_grande": False
    } 
    pedidos.append(pedido) 
    print("pedido registrado")

def buscar_pedido(pedidos, producto):
    for posicion in range (len(pedidos)):
        if pedidos[posicion]["producto"].lower() == producto.lower():
            return posicion
    return -1

def calcular_subtotal(pedido):
    return pedido["cantidad"]*pedido["precio"]





def actualizar_cajas(pedidos):
    for pedido in pedidos:
        subtotal = calcular_subtotal(pedido)
        if subtotal >= umbral_caja_grande:
            pedido["caja_grande"] = True
        else:
            pedido["caja_grande"] = False

def mostrar_pedidos(pedidos):
    actualizar_cajas(pedidos)
    if len(pedidos) == 0:
        print("no hay pedidos registrados")
        return

    print("===== lista de pedidos===== ")
    for pedido in pedidos: 
        subtotal = calcular_subtotal (pedido)
        tipo_caja= "caja grande"if pedido["caja_grande"] else "caja estandar"
        print(f"Producto: {pedido['producto']}")
        print(f"Cantidad: {pedido['cantidad']}")
        print(f"Precio: ${pedido['precio']:.0f}")
        print(f"Subtotal: ${subtotal:.0f}")
        print(f"Tipo de caja: {tipo_caja}")
        print("*" * 45)        

def menu():
    pedidos =[]
    opcion =0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            registrar_pedido(pedidos)
        elif opcion== 2:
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
        elif opcion ==3:
            producto=input("ingrese el pedido que desea eliminar")
            posicion = buscar_pedido(pedidos, producto)
            if posicion ==-1:
                print("el pedido " + producto +"no se encuentra")
            else:
                pedidos.pop(posicion)
                print("pedido eliminado")
        elif opcion ==4:
            actualizar_cajas(pedidos)
            print("tipos de caja actualizados.")

        elif opcion ==5:
            mostrar_pedidos(pedidos)

    print("Gracias por usar el registro de pedidos")

menu()