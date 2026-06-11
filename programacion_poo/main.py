# ==========================================
# Programa principal
# Biblioteca usando POO
# ==========================================

from mascota import Mascota


# Crear objetos

mascota1 = Mascota(
    "Fido",
    "perro",
    3
)

mascota2 = Mascota(
    "Mia",
    "gato",
    2
)

# Mostrar información

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()