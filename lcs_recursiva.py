import sys
sys.setrecursionlimit(100000)


def lcs_recursiva(a, b, contador=None):
    if contador is None:
        contador = [0]
    return _lcs(a, b, len(a), len(b), contador)


def _lcs(a, b, i, j, contador):
    contador[0] += 1

    if i == 0 or j == 0:
        return ""

    if a[i - 1] == b[j - 1]:
        return _lcs(a, b, i - 1, j - 1, contador) + a[i - 1]

    s1 = _lcs(a, b, i - 1, j, contador)
    s2 = _lcs(a, b, i, j - 1, contador)
    if len(s1) >= len(s2):
        return s1
    return s2


if __name__ == "__main__":
    cont = [0]
    print(lcs_recursiva("ABCBDAB", "BDCABA", cont))
    print("llamadas:", cont[0])
