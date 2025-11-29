nombre1 = input("¿Como te llamas Jugador 1?: ")
nombre2 = input("¿Como te llamas Jugador 2?: ")

contador = 0
cant_partidas = 3

puntos_jugador1 = 0
puntos_jugador2 = 0

while contador < cant_partidas:
    jugador1 = input("¡Hola " + nombre1 + "! ¿Que elijes? ¿piedra, papel o tijera: ").lower()
    jugador2 = input("¡Hola " + nombre2 + "! ¿Que elijes? ¿piedra, papel o tijera: ").lower()
    
    condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"

    contador += 1

    if jugador1 == jugador2:
        print("Ha sido un EMPATE")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado:",nombre1)
        puntos_jugador1 += 1
    else:
        print("Ha ganado:",nombre2)
        puntos_jugador2 += 1

if puntos_jugador1 > puntos_jugador2:
    print("EL GANADOR FINAL ES:", nombre1, "por", puntos_jugador1, "a", puntos_jugador2)
elif puntos_jugador1 < puntos_jugador2:
    print("EL GANADOR FINAL ES:", nombre2, "por", puntos_jugador2, "a", puntos_jugador1)
else:
    print("Han EMPATADO la partida total")
