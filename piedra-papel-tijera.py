# Desafío
# Se puede colocar el nombre en la segunda solicitud
# Lo ingresado por el usuario sea lowerCase de tal forma de comparar minúscula con minúscula
# Más de 1 turno con el bucle while

nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")
contador = 1
max_turnos = 4


while contador < max_turnos:
    jugador1 = input("¡Hola " + nombre1 + "! ¿Qué eliges? ¿Piedra, papel o tijeras?: ")
    jugador1 = jugador1.lower()
    jugador2 = input("¡Hola " + nombre2 + "! ¿Qué eliges? ¿Piedra, papel o tijeras?: ")
    jugador2 = jugador2.lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print('Ha ganado:', nombre1)
    else:
        print('Ha ganado:', nombre2)

    contador += 1
print("¡Gracias por jugar!")
