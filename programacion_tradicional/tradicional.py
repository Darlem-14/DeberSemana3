# Función para registrar una mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))
    return nombre, especie, edad

# Función para mostrar información
def mostrar_mascota(nombre, especie, edad):
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)

# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)