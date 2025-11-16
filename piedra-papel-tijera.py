nombre1= input("¿Como se llamara el jugador 1?: ")
nombre2= input("¿Como se llamara el jugador 2?: ")

jugador1 = input("¡Hola jugador1! ¿Que eliges? Piedra, Papel o Tijera: ")
jugador2 = input("¡Hola jugador2! ¿Que eliges? Piedra, Papel o Tijera: ")

condicion1 = jugador1 == "Piedra" and jugador2 == "Tijera"
condicion2 = jugador1 == "Papel" and jugador2 == "Piedra"
condicion3 = jugador1 == "Tijera" and jugador2 == "Piedra"

if jugador1 == jugador2:
    print("¡Ha sido un Empate!")
elif condicion1 or condicion2 or condicion3:
    print('Ha ganado', nombre1)
else:
    print('Ha ganado', nombre2)