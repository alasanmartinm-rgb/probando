UMBRAL_KWH = 1200.0


def mostrar_menu():
    # Esta función muestra las alternativas. La lectura se hace por separado.
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar equipo")
    print("2. Buscar equipo")
    print("3. Eliminar equipo")
    print("4. Actualizar revisión")
    print("5. Mostrar equipos")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    # Partimos con un valor fuera del rango para entrar al ciclo.
    numero = 0
    while numero < 1 or numero > 6:
        try:
            # input entrega texto. int falla si el texto no es un entero.
            numero = int(input("Elige una opción: "))
            if numero < 1 or numero > 6:
                print("Opción no válida. Elige del 1 al 6.")
        except ValueError:
            print("Ingresa un número entero.")
    # Llegamos aquí cuando numero está entre 1 y 6.
    return numero


def validar_codigo(codigo):
    # strip permite detectar un código compuesto solo por espacios.
    if codigo.strip() != "":
        return True
    else:
        return False


def validar_consumo(consumo):
    # El cero es válido para un equipo recién instalado sin uso.
    if consumo >= 0:
        return True
    else:
        return False


def validar_horas(horas):
    # El dato ya es entero. Aquí comprobamos que no sea negativo.
    if horas >= 0:
        return True
    else:
        return False


def agregar_equipo(equipos):
    # Validamos cada entrada antes de pedir la siguiente.
    codigo = input("Código: ")
    if not validar_codigo(codigo):
        print("Código inválido: no puede estar vacío.")
        # Volvemos al menú sin guardar un registro incompleto.
        return
    # El consumo acumulado puede incluir decimales.
    try:
        consumo = float(input("Consumo acumulado (kWh): "))
    except ValueError:
        print("Ingresa un valor numérico.")
        return
    if not validar_consumo(consumo):
        print("Consumo inválido: debe ser un número mayor o igual que 0.")
        return
    # La cantidad de horas de uso debe ser un número entero.
    try:
        horas = int(input("Horas de uso: "))
    except ValueError:
        print("Ingresa un valor numérico.")
        return
    if not validar_horas(horas):
        print("Horas inválidas: deben ser un número entero mayor o igual que 0.")
        return
    # Con los tres datos válidos, armamos el registro. El estado parte en False.
    equipo = {
        "codigo": codigo,
        "consumo": consumo,
        "horas": horas,
        "revision": False,
    }
    # append agrega el diccionario al final de la lista que recibió la función.
    equipos.append(equipo)
    print("Equipo registrado.")


def buscar_equipo(equipos, codigo):
    # Recorremos por índice porque el programa principal necesita la posición.
    for posicion in range(len(equipos)):
        # lower permite comparar ambos códigos sin distinguir mayúsculas.
        if equipos[posicion]["codigo"].lower() == codigo.lower():
            return posicion
    # Solo devolvemos -1 después de revisar toda la lista.
    return -1


def actualizar_revision(equipos):
    for equipo in equipos:
        # La igualdad cuenta: con 1200.0 kWh ya se requiere revisión técnica.
        if equipo["consumo"] >= UMBRAL_KWH:
            equipo["revision"] = True
        else:
            equipo["revision"] = False


def mostrar_equipo(equipo):
    # Buscar y listar comparten el formato de un registro.
    print("Código:", equipo["codigo"])
    print("Consumo (kWh):", equipo["consumo"])
    print("Horas de uso:", equipo["horas"])
    if equipo["revision"]:
        print("Estado: REQUIERE REVISION")
    else:
        print("Estado: OPERATIVO")


def mostrar_equipos(equipos):
    # Recalculamos cada estado antes de mostrar el listado.
    actualizar_revision(equipos)
    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return
    print("=== LISTA DE EQUIPOS ===")
    for equipo in equipos:
        mostrar_equipo(equipo)
        # El separador pertenece al listado, que puede contener varios equipos.
        print("*" * 45)


# programa principal
# Inicializamos la lista antes del ciclo para conservar los registros.
equipos = []
# Todavía no se ha elegido una opción. Con 0 la condición del while se cumple.
opcion = 0
while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        agregar_equipo(equipos)
    elif opcion == 2:
        # Usamos la posición devuelta para acceder al diccionario encontrado.
        codigo = input("Código a buscar: ")
        posicion = buscar_equipo(equipos, codigo)
        if posicion == -1:
            print("El equipo '" + codigo + "' no se encuentra registrado.")
        else:
            print("Posición:", posicion)
            mostrar_equipo(equipos[posicion])
    elif opcion == 3:
        # Reutilizamos la búsqueda para decidir si podemos eliminar.
        codigo = input("Código a eliminar: ")
        posicion = buscar_equipo(equipos, codigo)
        if posicion == -1:
            print("El equipo '" + codigo + "' no se encuentra registrado.")
        else:
            # pop elimina exactamente el elemento de la posición encontrada.
            equipos.pop(posicion)
            print("Equipo eliminado.")
    elif opcion == 4:
        actualizar_revision(equipos)
        # El menú confirma el resultado. La función solo actualiza los datos.
        print("Estados actualizados.")
    elif opcion == 5:
        mostrar_equipos(equipos)
# Con la opción 6 falla la condición del while y se muestra la despedida.
print("Gracias por usar el sistema. Vuelva pronto.")
