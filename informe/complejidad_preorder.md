# Informe de complejidad – Tree: Preorder Traversal

## 1. Descripción
El problema solicita recorrer un árbol binario en Preorder: raíz, subárbol izquierdo y subárbol derecho.

## 2. Diseño del algoritmo
1. Si la raíz es `None`, termina la llamada.
2. Imprime el dato del nodo actual.
3. Recorre recursivamente el hijo izquierdo.
4. Recorre recursivamente el hijo derecho.

## 3. Complejidad temporal
Sea `n` el número de nodos. Cada nodo se visita exactamente una vez y el trabajo realizado en cada visita es constante. Por tanto, la complejidad temporal es **O(n)**.

## 4. Complejidad espacial
La memoria adicional depende de la profundidad de la recursión, equivalente a la altura `h` del árbol: **O(h)**.
- Árbol balanceado: **O(log n)**.
- Peor caso (árbol degenerado): **O(n)**.

## 5. Conclusión
El algoritmo recorre todos los nodos una sola vez, por lo que su tiempo es lineal respecto al número de nodos. La memoria adicional depende de la altura del árbol.
