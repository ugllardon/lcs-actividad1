import random

from lcs_recursiva import lcs_recursiva
from lcs_hirschberg import lcs_hirschberg
from lcs_dinamica import lcs_dinamica, tabla_lcs


def es_subsecuencia(s, cadena):
    it = iter(cadena)
    return all(c in it for c in s)


CASOS = [
    ("", "", 0),
    ("ABC", "", 0),
    ("", "ABC", 0),
    ("A", "A", 1),
    ("A", "B", 0),
    ("ABC", "DEF", 0),
    ("ABCDE", "ABCDE", 5),
    ("ABCBDAB", "BDCABA", 4),
    ("AGGTAB", "GXTXAYB", 4),
    ("ACCGGTCGAGTGCGCGGAAGCCGGCCGAA", "GTCGTTCGGAATGCCGTTGCTCTGTAAA", 20),
]


def comprobar(nombre, funcion, a, b, esperado):
    r = funcion(a, b)
    ok = len(r) == esperado and es_subsecuencia(r, a) and es_subsecuencia(r, b)
    if not ok:
        print(f"  FALLO {nombre}: a={a!r} b={b!r} -> {r!r} (esperado longitud {esperado})")
    return ok


def ejecutar_tests():
    print("Ejecutando tests...")
    total = 0
    fallos = 0

    for a, b, esperado in CASOS:
        versiones = [("dinamica", lcs_dinamica), ("hirschberg", lcs_hirschberg)]

        if len(a) + len(b) <= 20:
            versiones.append(("recursiva", lcs_recursiva))
        for nombre, f in versiones:
            total += 1
            if not comprobar(nombre, f, a, b, esperado):
                fallos += 1

    random.seed(7)
    for _ in range(200):
        a = "".join(random.choice("ACGT") for _ in range(random.randint(0, 9)))
        b = "".join(random.choice("ACGT") for _ in range(random.randint(0, 9)))
        esperado = tabla_lcs(a, b)[len(a)][len(b)]
        for nombre, f in [("dinamica", lcs_dinamica), ("hirschberg", lcs_hirschberg), ("recursiva", lcs_recursiva)]:
            total += 1
            if not comprobar(nombre, f, a, b, esperado):
                fallos += 1

    print(f"Tests: {total - fallos}/{total} correctos")
    return fallos == 0


if __name__ == "__main__":
    ejecutar_tests()
