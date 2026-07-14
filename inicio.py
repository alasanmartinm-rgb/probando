print ("arreglo 1")
print ( "resuelto 3")
print ("funcional")
print("malva")


stock= 100
while True:
    try:
        opcion = int(input("ingrese cuantos malva"))
        if opcion > 0 and opcion < 5:
          opcion = stock - opcion  
    except ValueError:
        print("error, ingrese numero entero")

#alo soy yo el chupa