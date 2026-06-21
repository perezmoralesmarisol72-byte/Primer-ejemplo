def menu():
    # Creo una lista vacía para ir guardando los productos
    inventario = []
    
    # Un ciclo infinito para que el menú se muestre todo el tiempo hasta que decida salir
    while True:
        # Imprimo las opciones del menú en la pantalla
        print("\nInventario")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Vender producto")
        print("4. Salir")
        
        # Le pido al usuario que elija una opción
        opcion = input("Seleccione una opción: ")
        
        #  OPCIÓN 1: Agrega un producto
        if opcion == '1':
            nombre = input("Ingrese el nombre del producto: ")
            # Uso try por si el usuario escribe letras en la cantidad y evitar que el programa truene
            try:
                cantidad = int(input("Ingrese la cantidad: "))
                encontrado = False
                
                # Busco en la lista si el producto ya existe
                for producto in inventario:
                    if producto[0].lower() == nombre.lower():
                        # Si ya existe, solo le sumo la nueva cantidad al inventario
                        producto[1] += cantidad
                        encontrado = True
                        print("Cantidad actualizada.")
                        break # Salgo del for porque ya lo encontré
                
                # Si recorrí toda la lista y no existía, lo agrego como un producto nuevo
                if not encontrado:
                    inventario.append([nombre, cantidad])
                    print("Producto agregado.")
            except ValueError:
                # Si metieron letras en la cantidad, cacho el error y aviso
                print("Error: La cantidad debe ser un número entero.")
        
        #  OPCIÓN 2: Mostrar inventario
        elif opcion == '2':
            print("\nInventario actual:")
            # Recorro la lista y voy mostrando el nombre y la cantidad de cada uno
            for producto in inventario:
                print(f"Producto: {producto[0]} | Cantidad: {producto[1]}")
        
        #  OPCIÓN 3: Vender producto
        elif opcion == '3':
            nombre = input("Ingrese el nombre del producto a vender: ")
            encontrado = False
            
            
            for i in range(len(inventario)):
                if inventario[i][0].lower() == nombre.lower():
                    # Con .pop(i) elimino el producto completo de la lista
                    inventario.pop(i)
                    print(f"Producto '{nombre}' vendido y retirado del inventario.")
                    encontrado = True
                    break # Salgo del ciclo porque ya lo borré
            
            # Si terminó el ciclo y no cambió la variable, aviso que no estaba
            if not encontrado:
                print("Producto no encontrado.")
                
        # OPCIÓN 4: Salir
        elif opcion == '4':
            print("Saliendo del sistema...")
            break # Rompe el ciclo while True y termina el programa
            
        # Opcion no valida
        else:
            print("Opción no válida.")

# El disparador para que el menú empiece a correr
if __name__ == "__main__":
    menu()