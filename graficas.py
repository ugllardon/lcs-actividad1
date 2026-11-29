import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CARPETA = "graficas"


def guardar(nombre):
    os.makedirs(CARPETA, exist_ok=True)
    ruta = os.path.join(CARPETA, nombre)
    plt.tight_layout()
    plt.savefig(ruta, dpi=120)
    plt.close()
    print("  guardada", ruta)


def dibujar(filas_grandes, filas_pequenos):
    print("\nGenerando graficas...")
    n = [f[0] for f in filas_grandes]

    plt.figure(figsize=(6, 4))
    plt.plot(n, [f[2] for f in filas_grandes], "o-", label="C - Prog. dinámica")
    plt.plot(n, [f[3] for f in filas_grandes], "s-", label="B - Hirschberg")
    plt.xlabel("Longitud de las cadenas (n)")
    plt.ylabel("Tiempo de CPU (s)")
    plt.title("Tiempo de CPU, cadenas grandes")
    plt.legend()
    plt.grid(alpha=0.3)
    guardar("tiempo_B_C.png")

    plt.figure(figsize=(6, 4))
    plt.plot(n, [f[4] for f in filas_grandes], "o-", label="C - Prog. dinámica")
    plt.plot(n, [f[5] for f in filas_grandes], "s-", label="B - Hirschberg")
    plt.yscale("log")
    plt.xlabel("Longitud de las cadenas (n)")
    plt.ylabel("Memoria máxima (KB, escala log)")
    plt.title("Memoria máxima, cadenas grandes")
    plt.legend()
    plt.grid(alpha=0.3, which="both")
    guardar("memoria_B_C.png")

    np_ = [f[0] for f in filas_pequenos]
    plt.figure(figsize=(6, 4))
    plt.plot(np_, [f[1] for f in filas_pequenos], "o-", label="A - llamadas recursivas")
    plt.plot(np_, [f[2] for f in filas_pequenos], "s-", label="C - celdas calculadas")
    plt.yscale("log")
    plt.xlabel("Longitud de las cadenas (n)")
    plt.ylabel("Operaciones (escala log)")
    plt.title("Recursiva directa vs tabla")
    plt.legend()
    plt.grid(alpha=0.3, which="both")
    guardar("llamadas_A_vs_C.png")

    plt.figure(figsize=(6, 4))
    plt.plot(np_, [f[3] for f in filas_pequenos], "o-", label="A - Recursiva")
    plt.plot(np_, [f[4] for f in filas_pequenos], "s-", label="C - Prog. dinámica")
    plt.plot(np_, [f[5] for f in filas_pequenos], "^-", label="B - Hirschberg")
    plt.yscale("log")
    plt.xlabel("Longitud de las cadenas (n)")
    plt.ylabel("Tiempo de CPU (s, escala log)")
    plt.title("Tiempo de CPU, cadenas pequeñas")
    plt.legend()
    plt.grid(alpha=0.3, which="both")
    guardar("tiempo_pequenas.png")
