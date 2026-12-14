"""
ajustes.py · versión RA2
Valores del juego «Excavación en el Estanque de Tormentas».
El grupo pone sus propios valores en el bloque VUESTRO JUEGO
y toma decisiones con if, elif y else en el bloque DECISIONES.
Va en la carpeta del juego, junto a main.py. Se ejecuta con: python main.py

Grupo: Grupo N - 2º SMR B          # TODO: pon el número o el nombre de tu grupo
Componentes: PENDIENTE              # TODO: nombre y apellidos de todo el grupo
Fecha: 09/12/2026
Módulo: CMO316 Programación en Python
"""

# ============ AJUSTES DE BASE (ya están hechos: no los toquéis) ============
ANCHO = 1280               # ancho de la ventana, en píxeles
ALTO = 720                 # alto de la ventana, en píxeles
FPS = 60                   # imágenes por segundo
CASILLA = 52               # lado de cada cuadradito en la pantalla, en píxeles
REJILLA_X = 56             # dónde empieza la cuadrícula, desde la izquierda
REJILLA_Y = 118            # dónde empieza la cuadrícula, desde arriba
VER_FOSILES = False        # truco: con True se ven los huesos sin excavar

# ============ VUESTRO JUEGO ============

# --- VARIABLES (del RA1: copiad aquí las vuestras o dejad estas) ---
TITULO = "Excavación en el Estanque de Tormentas"
SUBTITULO = "Recupera los fósiles antes de quedarte sin presupuesto"
FILAS = 9                  # entre 6 y 9
COLUMNAS = 14              # entre 10 y 14
PRESUPUESTO = 300
EUROS_POR_FALLO = 20.0

# --- ENTRADA ---
NIVEL = input("Nivel (facil, normal o dificil): ")
FOSILES_A_BUSCAR = int(input("¿Cuántos fósiles quieres buscar? (de 2 a 10): "))
CLAVE = input("Clave del truco (pulsa Enter si no la sabes): ")

# --- DECISIONES ---

# Reto 1 · if
# TODO: si CLAVE es igual a "arqueologia", pon VER_FOSILES a True
#       y muestra el mensaje "Truco activado: verás los fósiles."

if CLAVE == "arqueologia" :
    VER_FOSILES = True
    print ("Truco activado: verás los fósiles.")
        
# Reto 2 · if / else
# TODO: si FOSILES_A_BUSCAR es menor que 2 o mayor que 10,
#       muestra "Ese número no vale. Buscarás 5 fósiles." y pon FOSILES_A_BUSCAR a 5.
#       Si no, muestra "Número de fósiles correcto."
if FOSILES_A_BUSCAR < 2 or FOSILES_A_BUSCAR > 10:
    print ("Ese número no vale. Buscarás 5 fósiles.")
    FOSILES_A_BUSCAR = 5
else:
    print ("Número de fósiles correcto.")


# Reto 3 · if / elif / else
# TODO: según NIVEL, cambia el PRESUPUESTO:
#       "facil"   -> el doble
#       "normal"  -> se queda igual
#       "dificil" -> la mitad, sin decimales (usa //)
#       otra cosa -> muestra "Nivel desconocido. Jugarás en normal." y pon NIVEL a "normal"

if NIVEL == "facil":
    PRESUPUESTO = PRESUPUESTO * 2
elif NIVEL == "normal":
    PRESUPUESTO = PRESUPUESTO
elif NIVEL == "dificil":
    PRESUPUESTO=(PRESUPUESTO//2)
else:
    print("Nivel desconocido. Jugaras en normal.")
    NIVEL = "normal"

# --- OPERACIONES (ya están hechas) ---
ZONAS = FILAS * COLUMNAS
FOSILES_SORTEADOS = FOSILES_A_BUSCAR - 1
FALLOS_PERMITIDOS = int(PRESUPUESTO / EUROS_POR_FALLO)

# Reto 4 · if / elif / else
# TODO: crea la variable AVISO según FALLOS_PERMITIDOS:
#       20 o más      -> "Excavación tranquila: tienes fallos de sobra."
#       de 10 a 19    -> "Hay margen, pero no te confíes."
#       menos de 10   -> "¡Cuidado! Cada golpe cuenta."
#       (el AVISO sale en el juego, en la barra de abajo, al empezar)

if FALLOS_PERMITIDOS >= 20:
    AVISO = "Excavación tranquila: tienes fallos de sobra."
elif FALLOS_PERMITIDOS >= 10:
    AVISO = "Hay margen, pero no te confíes."
else:
    AVISO = "¡Cuidado! Cada golpe cuenta."

# --- SALIDA (ya está hecha) ---
print("Nivel:", NIVEL)
print("Zonas excavables:", ZONAS)
print("Fósiles que buscar:", FOSILES_A_BUSCAR)
print("Fósiles a sortear:", FOSILES_SORTEADOS)
print("Presupuesto:", PRESUPUESTO, "euros")
print("Coste por fallo:", EUROS_POR_FALLO, "euros")
print("Fallos permitidos:", FALLOS_PERMITIDOS)
print(AVISO)

# ============ COLORES (rojo, verde, azul, de 0 a 255 · ya están hechos) ============
FONDO = (43, 38, 32)
PAPEL = (243, 234, 216)
TINTA = (45, 38, 30)
OCRE = (217, 164, 65)
GRIS = (140, 128, 112)
VERDE = (91, 154, 91)
ROJO = (196, 85, 63)
TIERRA = [(112, 84, 58), (104, 78, 54)]
TIERRA_EXCAVADA = (196, 170, 130)
HUESO = (236, 226, 200)
HUESO_OSCURO = (176, 160, 128)
COLOR_PISTA = {1: (52, 92, 140), 2: (46, 112, 64), 3: (160, 64, 44), 4: (110, 52, 130)}
