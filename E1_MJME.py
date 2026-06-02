import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 1 ")
# ----------------------------------------------------------------
# Verificar acceso de empleados

# Tupla de nombre de Empleados
Empleados_Autorizados = ("Sofia", "María", "Jose", "Pablo", "Carlos", "Paula",
                          "Alejandro", "Melany", "Olivia", "Daniel")

print("- 📝 Verificación de acceso al sistema")

#Pedimos el nombre del usuario
Nombre = input("- 📌 Ingrese su nombre: ")

# Evaluamos si el nombre esta o no en la tupla
if Nombre in Empleados_Autorizados:
    #El nombre si esta en la tupla
    print(f"- ✅ Acceso autorizado a {Nombre}")
else:
    #El nombre no esta en la tupla
    print("- ❌ Acceso denegado. Usuario no autorizado")

# ----------------------------------------------------------------
