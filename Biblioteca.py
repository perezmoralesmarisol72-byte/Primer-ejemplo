# Lista global para almacenar los diccionarios de cada libro
biblioteca = []

# Registra un nuevo libro en el catálogo con stock inicial
def agregar_libro(t, a, g, c):
    biblioteca.append({'titulo': t, 'autor': a, 'genero': g, 'copias': c, 'prestados': 0})
    print(f"\n-> ¡{t} agregado!")

# Busca libros por cualquier criterio y muestra coincidencias sin distinguir mayúsculas
def buscar_libros(crit, val):
    # Comprensión de listas para filtrar de manera eficiente por el atributo dinámico
    res = [l for l in biblioteca if str(l.get(crit)).lower() == val.lower()]
    print(f"\n--- RESULTADOS ({crit}: {val}) ---")
    if not res: 
        print("No se encontraron resultados.")
    for l in res:
        print("BIBLIOTECA")
        print("1. Agregar Libro") 
        print("2. Buscar Libro")
        print("3. Prestar Libro")
        print("4. Devolver Libro")
        print("5. Ver Disponibles")
        print("6. Salir")
        op = input("Seleccione una opción: ").strip()

# Disminuye las copias disponibles e incrementa el contador de prestados
def prestar_libro(t):
    for l in biblioteca:
        # Validación: El título debe coincidir y debe haber stock disponible
        if l['titulo'].lower() == t.lower() and l['copias'] > 0:
            l['copias'] -= 1
            l['prestados'] += 1
            print("\n[OK] Libro prestado.")
            return # Rompe el ciclo tras realizar la transacción exitosa
    print("\n[!] No disponible o no existe.")

# Revierte el estado del préstamo incrementando las copias y decrementando prestados
def devolver_libro(t):
    for l in biblioteca:
        # Validación: Controla que el libro exista y que realmente se haya prestado
        if l['titulo'].lower() == t.lower() and l['prestados'] > 0:
            l['copias'] += 1
            l['prestados'] -= 1
            print("\n[OK] Libro devuelto.")
            return
    print("\n[!] Error en la devolución.")

# Filtra y despliega en consola únicamente los libros con stock mayor a cero
def mostrar_disponibles():
    print(" DISPONIBLES ")
    disp = [l for l in biblioteca if l['copias'] > 0]
    if not disp: 
        print("No hay libros.")
    for l in disp: 
        print(f"- {l['titulo']} ({l['copias']} copias)")

# Interfaz de línea de comandos en bucle infinito para el control del sistema
def menu():
    while True:
        print(" SISTEMA DE BIBLIOTECA")
        print("1. Agregar Libro")
        print("2. Buscar Libro")
        print("3. Prestar Libro")
        print("4. Devolver Libro")
        print("5. Ver Disponibles")
        print("6. Salir")
        op = input("Seleccione una opción: ").strip()
        if op == '1':
            agregar_libro(input("Título: "), input("Autor: "), input("Género: "), int(input("Copias: ")))
        elif op == '2':
            buscar_libros(input("Buscar por (titulo/autor/genero): ").strip(), input("Valor: ").strip())
        elif op == '3':
            prestar_libro(input("Título a prestar: ").strip())
        elif op == '4':
            devolver_libro(input("Título a devolver: ").strip())
        elif op == '5':
            mostrar_disponibles()
        elif op == '6':
            print("Saliendo...")
            break # Termina el bucle y cierra la ejecución de la app

# Punto de entrada principal del script
if __name__ == "__main__":
    menu()