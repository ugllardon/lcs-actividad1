import sys

from tests import ejecutar_tests
from experimentos import experimento_grandes, experimento_pequenos, estimar_recursiva


def main():
    if not ejecutar_tests():
        print("Hay tests que fallan, no se hacen los experimentos")
        sys.exit(1)

    grandes = experimento_grandes()
    pequenos = experimento_pequenos()
    estimar_recursiva(pequenos)

    try:
        from graficas import dibujar
        dibujar(grandes, pequenos)
    except ImportError:
        print("\nNo esta instalado matplotlib, no se generan las graficas")
        print("(pip install -r requirements.txt)")

    print("\nTerminado")


if __name__ == "__main__":
    main()
