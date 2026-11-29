import csv
import math
import os
import random
import time
import tracemalloc

from lcs_recursiva import lcs_recursiva
from lcs_hirschberg import lcs_hirschberg
from lcs_dinamica import lcs_dinamica

ALFABETO = "ACGT"
SEMILLA = 2025

TAMS_GRANDES = [125, 250, 500, 1000, 2000]
TAMS_PEQUENOS = [4, 6, 8, 10, 12, 14, 16, 18]
REPETICIONES = 3

CARPETA_RES = "resultados"


def cadena_aleatoria(n):
    return "".join(random.choice(ALFABETO) for _ in range(n))


def medir_tiempo(funcion, a, b, repeticiones):
    # en windows process_time tiene poca resolucion, por eso se repite hasta 0.2 s

    veces = 0
    t0 = time.process_time()
    while True:
        resultado = funcion(a, b)
        veces += 1
        if veces >= repeticiones and time.process_time() - t0 >= 0.2:
            break
    return (time.process_time() - t0) / veces, resultado


def medir_memoria(funcion, a, b):
    tracemalloc.start()
    funcion(a, b)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return pico / 1024


def guardar_csv(nombre, filas, cabecera):
    os.makedirs(CARPETA_RES, exist_ok=True)
    ruta = os.path.join(CARPETA_RES, nombre)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cabecera)
        w.writerows(filas)
    print("  guardado", ruta)


def experimento_grandes():
    print("\nExperimento 1: cadenas grandes (versiones B y C)")
    random.seed(SEMILLA)
    filas = []
    for n in TAMS_GRANDES:
        a = cadena_aleatoria(n)
        b = cadena_aleatoria(n)

        t_dp, r_dp = medir_tiempo(lcs_dinamica, a, b, REPETICIONES)
        t_h, r_h = medir_tiempo(lcs_hirschberg, a, b, REPETICIONES)
        m_dp = medir_memoria(lcs_dinamica, a, b)
        m_h = medir_memoria(lcs_hirschberg, a, b)

        if len(r_dp) != len(r_h):
            print("  OJO: las versiones no dan la misma longitud!")

        filas.append([n, len(r_dp), round(t_dp, 4), round(t_h, 4), round(m_dp, 1), round(m_h, 1)])
        print(f"  n={n:5d}  LCS={len(r_dp):5d}  tiempo C={t_dp:.3f}s B={t_h:.3f}s"
              f"  memoria C={m_dp:.0f}KB B={m_h:.0f}KB")

    guardar_csv("experimento1_grandes.csv", filas,
                ["n", "longitud_lcs", "tiempo_C_s", "tiempo_B_s", "memoria_C_KB", "memoria_B_KB"])
    return filas


def experimento_pequenos():
    print("\nExperimento 2: cadenas pequeñas (las tres versiones)")
    random.seed(SEMILLA + 1)
    filas = []
    for n in TAMS_PEQUENOS:
        t_rec = t_dp = t_h = 0
        m_rec = 0
        llamadas = 0
        parejas = 3
        for _ in range(parejas):
            a = cadena_aleatoria(n)
            b = cadena_aleatoria(n)
            cont = [0]
            r = lcs_recursiva(a, b, cont)
            llamadas += cont[0]
            t_rec += medir_tiempo(lcs_recursiva, a, b, 1)[0]
            m_rec += medir_memoria(lcs_recursiva, a, b)
            t_dp += medir_tiempo(lcs_dinamica, a, b, REPETICIONES)[0]
            t_h += medir_tiempo(lcs_hirschberg, a, b, REPETICIONES)[0]
            if len(r) != len(lcs_dinamica(a, b)):
                print("  OJO: la recursiva no coincide!")

        filas.append([n, llamadas // parejas, (n + 1) * (n + 1),
                      round(t_rec / parejas, 5), round(t_dp / parejas, 6), round(t_h / parejas, 6),
                      round(m_rec / parejas, 1)])
        print(f"  n={n:3d}  llamadas A={llamadas // parejas:10d}  celdas C={(n + 1) ** 2:4d}"
              f"  tiempo A={t_rec / parejas:.4f}s")

    guardar_csv("experimento2_pequenos.csv", filas,
                ["n", "llamadas_A", "celdas_C", "tiempo_A_s", "tiempo_C_s", "tiempo_B_s", "memoria_A_KB"])
    return filas


def estimar_recursiva(filas_pequenos):
    xs = [f[0] for f in filas_pequenos]
    ys = [math.log(f[1]) for f in filas_pequenos]

    k = len(xs)
    mx, my = sum(xs) / k, sum(ys) / k
    pendiente = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    factor = math.exp(pendiente)

    ultima = filas_pequenos[-1]
    seg_por_llamada = ultima[3] / ultima[1]

    print(f"\nEstimacion version A: las llamadas se multiplican por {factor:.2f} por cada simbolo")
    estimaciones = []
    for n in [20, 30, 50, 125]:
        llamadas = ultima[1] * factor ** (n - ultima[0])
        segundos = llamadas * seg_por_llamada
        anios = segundos / (3600 * 24 * 365)
        estimaciones.append([n, f"{llamadas:.2e}", f"{segundos:.2e}", f"{anios:.2e}"])
        print(f"  n={n:4d}  ~{llamadas:.2e} llamadas  ~{segundos:.2e} s  (~{anios:.2e} anios)")
    guardar_csv("estimacion_recursiva.csv", estimaciones, ["n", "llamadas", "segundos", "anios"])
    return factor, seg_por_llamada
