
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = RAIZ / "ejercicio_2_qheap1" / "solucion.cpp"

casos = [
    {
        "nombre": "Ejemplo de HackerRank",
        "entrada": "5\n1 4\n1 9\n3\n2 4\n3\n",
        "esperado": "4\n9"
    },
    {
        "nombre": "Operaciones combinadas",
        "entrada": (
            "12\n1 10\n1 5\n1 20\n1 3\n3\n"
            "2 3\n3\n2 10\n3\n1 -2\n3\n2 20\n"
        ),
        "esperado": "3\n5\n5\n-2"
    },
    {
        "nombre": "Numeros negativos",
        "entrada": "7\n1 -10\n1 -20\n1 5\n3\n2 -20\n3\n2 5\n",
        "esperado": "-20\n-10"
    },
    {
        "nombre": "Eliminar ultimo elemento",
        "entrada": "5\n1 8\n3\n2 8\n1 15\n3\n",
        "esperado": "8\n15"
    },
    {
        "nombre": "Insercion descendente",
        "entrada": "7\n1 50\n1 40\n1 30\n1 20\n1 10\n3\n2 10\n",
        "esperado": "10"
    },
    {
        "nombre": "Eliminaciones consecutivas",
        "entrada": "9\n1 3\n1 6\n1 9\n3\n2 3\n3\n2 6\n3\n2 9\n",
        "esperado": "3\n6\n9"
    }
]

def ejecutar_pruebas():
    aprobadas = 0

    with TemporaryDirectory() as carpeta:
        ejecutable = Path(carpeta) / "solucion.exe"

        subprocess.run(
            [
                "g++", "-std=c++17", "-Wall", "-Wextra",
                str(FUENTE), "-o", str(ejecutable)
            ],
            check=True
        )

        for caso in casos:
            try:
                resultado = subprocess.run(
                    [str(ejecutable)],
                    input=caso["entrada"],
                    capture_output=True,
                    text=True,
                    timeout=5,
                    check=True
                )

                salida = resultado.stdout.strip()

                if salida == caso["esperado"]:
                    print(f"[OK] {caso['nombre']}")
                    aprobadas += 1
                else:
                    print(f"[ERROR] {caso['nombre']}")
                    print(f"Esperado: {caso['esperado']}")
                    print(f"Obtenido: {salida}")

            except subprocess.TimeoutExpired:
                print(f"[ERROR] {caso['nombre']}: tiempo excedido")

            except subprocess.CalledProcessError:
                print(f"[ERROR] {caso['nombre']}: fallo de ejecucion")

    print(f"\nPruebas aprobadas: {aprobadas}/{len(casos)}")
    return aprobadas == len(casos)


if __name__ == "__main__":
    raise SystemExit(0 if ejecutar_pruebas() else 1)
