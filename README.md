# Actividad 1 - LCS (Diseño avanzado de algoritmos)

Tres versiones de la subsecuencia común más larga (LCS) y comparación de tiempo y memoria:

- `lcs_recursiva.py` - Versión A, recursiva directa sin memorización
- `lcs_hirschberg.py` - Versión B, divide y vencerás (Hirschberg)
- `lcs_dinamica.py` - Versión C, programación dinámica tabular
- `tests.py` - juego de pruebas
- `experimentos.py` - mediciones de tiempo de CPU y memoria máxima
- `graficas.py` - gráficas con matplotlib
- `main.py` - lo ejecuta todo

## Cómo ejecutarlo

Necesita Python 3 (probado con 3.12).

```
pip install -r requirements.txt
python main.py
```

Los resultados se guardan en `resultados/` (CSV) y las gráficas en `graficas/`.
Tarda unos 2-3 minutos, sobre todo por la versión recursiva.
