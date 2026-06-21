import random

def jugar_adivina_el_numero():
    # Pongo el título del juego en la pantalla
    print("Adivina el numero")
   
    # La máquina elige el numero secreto y guardo el límite de 10 intentos
    numero_secreto = random.randint(1, 100)
    intentos_maximos = 10
    intentos_realizados = 0

    # Este ciclo se repite mientras me queden intentos
    while intentos_realizados < intentos_maximos:
        # Le pido el numero al jugador y le muestro qué intento va
        entrada = input(f"\nIntento {intentos_realizados + 1} de {intentos_maximos}. Ingresa tu numero: ")
        
        # Si el usuario escribe letras o símbolos en vez de un numero
        if not entrada.isdigit():
            print("Por favor, ingresa un numero entero válido.")
            continue  # Vuelve a pedir el numero sin gastar turno
            
        # Paso el texto a numero real y sumo 1 al contador de intentos
        intento = int(entrada)
        intentos_realizados += 1 
        
        # Comparo el numero del usuario con el secreto para darle pistas
        if intento < numero_secreto:
            print("¡Muy bajo! Intenta con un numero mayor.")
        elif intento > numero_secreto:
            print("¡Muy alto! Intenta con un numero menor.")
        else:
            # Si le atino, aviso que gano y corto el juego con el return
            print(f"Adivinaste el numero en {intentos_realizados} intentos.")
            return 

    # Si sale del ciclo while significa que perdio porque se quedó sin vidas
    print(f"\n¡Se te acabaron los intentos! El numero secreto era: {numero_secreto}")

# Esto es para que el juego arranque automáticamente al darle a "Play"
if __name__ == "__main__":
    jugar_adivina_el_numero()