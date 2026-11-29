def ultima_fila(a, b):
    anterior = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        actual = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                actual[j] = anterior[j - 1] + 1
            else:
                actual[j] = max(anterior[j], actual[j - 1])
        anterior = actual
    return anterior


def lcs_hirschberg(a, b):
    if len(a) == 0 or len(b) == 0:
        return ""
    if len(a) == 1:
        if a in b:
            return a
        return ""

    mitad = len(a) // 2
    a_izq = a[:mitad]
    a_der = a[mitad:]

    fila_izq = ultima_fila(a_izq, b)
    fila_der = ultima_fila(a_der[::-1], b[::-1])

    n = len(b)
    mejor_k = 0
    mejor_valor = -1
    for k in range(n + 1):
        valor = fila_izq[k] + fila_der[n - k]
        if valor > mejor_valor:
            mejor_valor = valor
            mejor_k = k

    return lcs_hirschberg(a_izq, b[:mejor_k]) + lcs_hirschberg(a_der, b[mejor_k:])


if __name__ == "__main__":
    print(lcs_hirschberg("ABCBDAB", "BDCABA"))
