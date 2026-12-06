import numpy as np
import matplotlib.pyplot as plt

equipos = np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=0,
    dtype=str,
    encoding="utf-8"
)

datos_numericos = np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int
)

ganados = datos_numericos[:, 0]
empatados = datos_numericos[:, 1]
perdidos = datos_numericos[:, 2]
goles_favor = datos_numericos[:, 3]
goles_contra = datos_numericos[:, 4]

puntos = (ganados * 3) + (empatados * 1) + (perdidos * 0)

diferencia_goles = goles_favor - goles_contra

tabla_salida = np.column_stack((equipos, puntos, diferencia_goles))

np.savetxt(
    "tabla_posiciones.csv",
    tabla_salida,
    delimiter=",",
    fmt="%s",
    header="Equipo,Puntos,Diferencia_Goles",
    comments="",
    encoding="utf-8"
)

plt.figure(figsize=(12, 6))
plt.bar(equipos, puntos, color="#9f13ce")

plt.title("Puntos obtenidos por equipo - Champions League")
plt.xlabel("Equipo")
plt.ylabel("Puntos")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("puntos_champions.png")
plt.show()
