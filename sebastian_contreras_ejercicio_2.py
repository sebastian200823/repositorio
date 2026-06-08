espacios_disponibles = 60
registro_ocupaciones = 0
registro_liberaciones = 0
print("¡¡Bienvenido al sistema de gestión de espacios del Almacén Industrial!!")
print("MENU PRINCIPAL")
print("1.- espacios disponibles")
print("2.- ocupar espacios")
print("3.- liberar espacios")
print("4.- historial de ocupaciones")
print("5.- salir")

while True:
    opcion = int(input("Seleccione una opción del menú: "))
    
    if opcion == 1:
        print(f"Espacios disponibles: {espacios_disponibles}")

    elif opcion == 2:
        a=int(input("Ingrese la cantidad de espacios a ocupar: "))
        if a>0 and a<=espacios_disponibles:
            if espacios_disponibles==0:
                print("No hay espacios disponibles para ocupar.")
            else:
                espacios_disponibles -= a
                registro_ocupaciones += 1
                print(f"Espacios ocupados: {a}. Espacios restantes: {espacios_disponibles}")
        else:
            print("Cantidad inválida. Por favor, ingrese un número positivo que no exceda los espacios disponibles.")

    elif opcion ==3:
        b=int(input("ingrese la cantidad de espeacios que desea liberar: "))
        if b>0 and b<=60-espacios_disponibles:
            espacios_disponibles += b
            print(f"Espacios liberados: {b}. Espacios disponibles: {espacios_disponibles}")
            registro_liberaciones += 1
        else:
            print("Cantidad inválida. Por favor, ingrese un número positivo que no exceda los espacios ocupados.")

    elif opcion == 4:
        print(f"Historial de ocupaciones: {registro_ocupaciones} veces en la sesion")
        print(f"Historial de liberaciones: {registro_liberaciones} veces en la sesion")

    elif opcion == 5:
        print("Gracias por utilizar nuestro software, hasta la próxima")
        break
