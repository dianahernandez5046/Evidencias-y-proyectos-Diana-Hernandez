#proyecto final

# los import para que detecte estos datos
import time
import random
import os
puntos = 0

# while para que continue el ciclo
while True:
    recuadro = [
        ["[  ]", "[  ]", "[  ]",],
        ["[  ]", "[  ]", "[  ]",],
        ["[  ]", "[  ]", "[  ]",],
    ]
#diccionario con las coordenadas
    tabla = {"1":(0,0), "2":(0,1), "3":(0,2),
"4":(1,0), "5":(1,1), "6":(1,2),
"7":(2,0), "8":(2,1), "9":(2,2),}
    fa = random.randint(0, 2)
    ca = random.randint(0, 2)
    recuadro[fa][ca] = "[🐀]"
#esto lo tuve que copiar, es para limpiar la terminal
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Puntos:", puntos)
#esto es para que no imprima comillas
    for fila in recuadro:
        print(" ".join(fila))
#este pedazo mantiene el cronometro
    inicio = time.time()
    tecla = input()
    tiempo = time.time()-inicio
    if tabla.get(tecla) == (fa, ca) and tiempo <= 3:
        puntos += 1
        if puntos == 10:
            print("FELICIDADES, YA GANASTE")
            break
#el final del codigo y condicion de victoria