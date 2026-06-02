import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 5 ")
# ----------------------------------------------------------------

# Creamos una tupla que contenga opciones de menu como pares
Menu_Soporte = (
    ("1", "Ver tickets abiertos"),
    ("2", "Registrar nuevo ticket"),
    ("3", "Carrar ticket"),
    ("4", "Salir del sistema")
)

# Imprimimos un titulo
print("-  Menú de soporte técnico")

# Mostramos las opciones almacenadas en la tupla
for Codigo, Descripcion in Menu_Soporte:
    print(f"{Codigo}. {Descripcion}")

# Creamos un bucle para que el usuario pueda seleccionar las opciones
while True:
    # Solicitamos al usuario que ingrese el numero de opcion
    Opcion = input("- 📌 Seleccione una opcion (1-4): ")

    if Opcion == "1":
        print("- 🧾 Mostrando tickets abiertos...")
    elif Opcion == "2":
        print("- 🧾 Iniciando registro de un nuevo ticket...")
    elif Opcion == "3":
        print("- 💵 Ticket cerrado correctamente...")
    elif Opcion == "4":
        print("- ✅ Saliendo del sistema...")
        # Rompemos el bucle para salir
        break
    else:
        print("- ❌ Opcion invalida. Intente nuevamente.")
        

# ----------------------------------------------------------------
