import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 3 ")
# ----------------------------------------------------------------

 # Generamos una tupla que almacene salarios de empleados
Salarios = (5500, 6200, 4800, 7100, 5900)

# Iniciamos un conteo para la suma total
Total = 0

# Recorremos la tupla y sumamos los salarios de la misma
for Salario in Salarios:
    Total += Salario

# Mostramos el total de la suma
print("- 💵 Total de Salarios a pagar este mes: Q", Total)

# ----------------------------------------------------------------