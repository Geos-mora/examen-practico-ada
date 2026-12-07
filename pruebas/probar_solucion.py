from contextlib import redirect_stdout
from io import StringIO
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "ejercicio_1_preorder"))
from solucion import preOrder


class Node:
    def __init__(self, info, left=None, right=None):
        self.info = info
        self.left = left
        self.right = right


def recorrido(root):
    salida = StringIO()
    with redirect_stdout(salida):
        preOrder(root)
    return salida.getvalue().strip()


def ejecutar_pruebas():
    # Ejemplo del enunciado.
    arbol = Node(1, right=Node(2, right=Node(5, Node(3, right=Node(4)), Node(6))))
    assert recorrido(arbol) == "1 2 5 3 4 6"
    print("Prueba 1 superada: 1 2 5 3 4 6")

    # Árbol con dos subárboles.
    arbol = Node(10, Node(5, Node(3), Node(7)), Node(20))
    assert recorrido(arbol) == "10 5 3 7 20"
    print("Prueba 2 superada: 10 5 3 7 20")

    # Un solo nodo.
    arbol = Node(8)
    assert recorrido(arbol) == "8"
    print("Prueba 3 superada: 8")

    # Árbol vacío.
    assert recorrido(None) == ""
    print("Prueba 4 superada: árbol vacío")


if __name__ == "__main__":
    ejecutar_pruebas()
