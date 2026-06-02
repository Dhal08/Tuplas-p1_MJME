import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 4 ")
# ----------------------------------------------------------------

# Definimos tuplas con nombres de empleados por dia
Lunes = ("Ariana", "Jose", "Carlos")
Martes = ("Ariana", "Luis", "")
Miercoles = ("Carlos", "Jose", "Carolina")
Jueves = ("Ariana", "Carlos", "Luis")
Viernes = ("Jose", "Carolina", "Luis")

# Ingreso de nombre del empleado
Nombre = input("- 📌 Ingrese el nombre del empleado para verificar su asistencia: ")

# Iniciamos un contador de días

Presente = 0

# Verificamos si el empleado estuvo presente

if Nombre in Lunes:
    Presente += 1
if Nombre in Martes:
    Presente += 1
if Nombre in Miercoles:
    Presente += 1
if Nombre in Jueves:
    Presente += 1
if Nombre in Viernes:
    Presente += 1

# Mostramos cuantos dias asistió el empleado
print(f"- 📌 {Nombre} asistió {Presente} días esta semana.")

# ----------------------------------------------------------------
