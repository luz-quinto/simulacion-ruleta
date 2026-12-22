import random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

ORDEN = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10,
         5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
ROJOS = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
ANCHO = 360 / 37

colores = []
for n in ORDEN:
    if n == 0:
        colores.append("green")
    elif n in ROJOS:
        colores.append("red")
    else:
        colores.append("black")

fig, ax = plt.subplots(figsize=(6, 6.5))
estado = {"angulo": 90 + ANCHO / 2, "velocidad": 0, "girando": False, "giros": 0}


def color_de(numero):
    if numero == 0:
        return "VERDE"
    if numero in ROJOS:
        return "ROJO"
    return "NEGRO"


def numero_actual():
    indice = int(((estado["angulo"] - 90) % 360) // ANCHO)
    return ORDEN[indice]


def dibujar(mensaje):
    ax.clear()
    ax.pie([1] * 37, colors=colores, startangle=estado["angulo"], counterclock=False,
           labels=ORDEN, labeldistance=0.82, textprops={"color": "white", "fontsize": 8},
           wedgeprops={"edgecolor": "gold", "linewidth": 1})
    ax.add_patch(plt.Circle((0, 0), 0.25, color="goldenrod"))
    ax.plot([0], [1.08], marker="v", markersize=18, color="blue")
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.25)
    ax.set_title(mensaje, fontsize=14)


def girar(evento=None):
    if not estado["girando"]:
        estado["velocidad"] = random.uniform(20, 35)
        estado["girando"] = True


def actualizar(frame):
    if estado["girando"]:
        estado["angulo"] -= estado["velocidad"]
        estado["velocidad"] *= 0.98
        if estado["velocidad"] < 0.15:
            estado["girando"] = False
            estado["giros"] += 1
            n = numero_actual()
            dibujar(f"Giro {estado['giros']}: salió el {n} ({color_de(n)})\nPresiona ESPACIO para girar otra vez")
            return
        dibujar("Girando...")


fig.canvas.mpl_connect("key_press_event", lambda e: girar() if e.key == " " else None)
fig.canvas.mpl_connect("button_press_event", girar)

dibujar("RULETA EUROPEA\nPresiona ESPACIO o haz clic para girar")
animacion = FuncAnimation(fig, actualizar, interval=30, cache_frame_data=False)
plt.show()
