import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2 ")
# ----------------------------------------------------------------

# Añadimos una tupla con el nombre de los productos y luego el precio
Productos = (("Laptop", 6500), ("Monitor", 1800), ("Telado", 250), ("Mouse", 120))

#Mostrar el listado de los datos añadidos en la tupla
print("- 📝 Listado de productos tecnologicos disponibles: ")

for Producto, Precio in Productos:
    print(f"- {Producto}: Q{Precio}")

# ----------------------------------------------------------------
