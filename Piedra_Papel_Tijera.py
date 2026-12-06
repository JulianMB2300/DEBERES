# Juego de Piedra, Papel o Tijera
# El jugador se enfrenta a la computadora durante cinco rondas.

import random

opciones = ("piedra", "papel", "tijera")

print("PIEDRA, PAPEL O TIJERA")

# Esta variable permite repetir la partida cuando el jugador pide revancha.
revancha = "si"

while revancha == "si":
    # Los puntos y el contador se reinician al comenzar cada partida.
    puntos_jugador = 0
    puntos_cpu = 0
    ronda = 1

    while ronda <= 5:
        print("\nRONDA", ronda)

        # Se solicita una jugada hasta que sea una de las tres opciones.
        jugador = input("Escribe piedra, papel o tijera: ")

        while jugador not in opciones:
            print("Opcion no valida. Intenta nuevamente.")
            jugador = input("Escribe piedra, papel o tijera: ")

        # La computadora selecciona una jugada al azar.
        computadora = random.choice(opciones)

        print("Tu jugada:", jugador, "| Computadora:", computadora)

        # Se comparan las jugadas y se actualiza el marcador.
        if jugador == computadora:
            print("EMPATE")

        elif (
            (jugador == "piedra" and computadora == "tijera")
            or (jugador == "papel" and computadora == "piedra")
            or (jugador == "tijera" and computadora == "papel")
        ):
            puntos_jugador = puntos_jugador + 1
            print("GANASTE ESTA RONDA")

        else:
            puntos_cpu = puntos_cpu + 1
            print("LA COMPUTADORA GANA ESTA RONDA")

        # Cada jugada válida cuenta como una ronda, incluso si hay empate.
        ronda = ronda + 1

    # Al terminar las cinco rondas se muestra el marcador final.
    print("\nFIN DE LA PARTIDA")
    print("Puntos del jugador:", puntos_jugador)
    print("Puntos de la computadora:", puntos_cpu)

    # Se determina quién ganó la partida completa.
    if puntos_jugador > puntos_cpu:
        print("¡FELICIDADES! GANASTE LA PARTIDA")
    elif puntos_cpu > puntos_jugador:
        print("LA COMPUTADORA GANO LA PARTIDA")
    else:
        print("LA PARTIDA TERMINO EN EMPATE")

    # Se pregunta si el jugador quiere comenzar otra partida.
    revancha = input("\n¿Deseas una REVANCHA? (si/no): ")

print("Fin del juego")
