

#Tuplas 
#EAAR

#Crear nueva tupla

import pyfiglet


titulo = pyfiglet.figlet_format("Verificacion")

from colorama import init, Fore, Style
init()
print(Fore.RED+ titulo + Style.RESET_ALL)
print(Fore.RED)

#Verificacion
empleados = ("Angel", "Eddy", "Elias" , "Flor" , "Carmen" , "Monica", "Gabriel" , "Marvin" , "Alan" , "Erick")


print("🔑 PIN DE VERIFICACION")

#Solicitar el nombre
clave = input("👤 Ingrese su nombre: ").strip()

#Verificar si el nombre esta en la lista
if clave in empleados:
    print("Usted esta en la lista 🟢")
else:
    print("Usted no esta en la lista 🔴")

