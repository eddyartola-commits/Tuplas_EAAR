#EAAR
#Tuplas en Python
import pyfiglet

titulo = pyfiglet.figlet_format("Asistencia")
from colorama import init, Fore, Style
init()
print(Fore.BLUE+ titulo + Style.RESET_ALL)
print(Fore.RED)

Lunes = ("Jose", "Eddy", "Erick")
martes = ("Roberto", "Monica", "Luis")
miercoles = ("Roberto", "Monica", "Diego")
jueves = ("Eddy", "Erick", "Diego")
viernes = ("Roberto", "Eddy", "Edder")
# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("\n Ingrese el nombre del empleado para revisar su asistencia 📄 : ")
# Inicializamos el contador de dias presente
presente = 0
# Verificamos si el empleado estuvo presente cada día
if nombre in Lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1   
if nombre in viernes:
    presente += 1
#.Mostramos cuantos dias asistio el empleado
print(f" {nombre} asistio {presente} dias de la semana 😊")