# Análisis de complejidad computacional – QHEAP1

## 1. Descripción del problema

El ejercicio QHEAP1 de HackerRank consiste en implementar una estructura de datos que permita realizar tres operaciones:

- `1 v`: insertar el valor `v` en el montículo.
- `2 v`: eliminar el valor `v` del montículo.
- `3`: imprimir el elemento mínimo del montículo.

El objetivo es realizar estas operaciones eficientemente, evitando recorrer todos los elementos almacenados cada vez que se necesita consultar el mínimo o eliminar un valor.

**Enlace del ejercicio:** https://www.hackerrank.com/challenges/qheap1/problem

## 2. Estructuras de datos utilizadas

La solución fue implementada en C++ utilizando dos estructuras de datos:

- `vector<int> heap`: almacena los elementos del montículo mínimo.
- `unordered_map<int, int> posiciones`: almacena cada valor junto con su posición dentro del vector.

El montículo mínimo garantiza que cada nodo padre sea menor o igual que sus hijos. Por lo tanto, el elemento mínimo siempre se encuentra en la raíz.

La tabla hash permite localizar directamente la posición de un elemento sin realizar una búsqueda secuencial.

Para un nodo ubicado en la posición `i`, se utilizan las siguientes fórmulas:

- Padre: `(i - 1) / 2`.
- Hijo izquierdo: `2 * i + 1`.
- Hijo derecho: `2 * i + 2`.

## 3. Análisis de complejidad temporal

Se define `n` como la cantidad de elementos almacenados en el montículo y `q` como la cantidad total de consultas.

### 3.1. Función intercambiar()

Esta función intercambia dos elementos del vector y actualiza sus posiciones en la tabla hash.

Realiza un intercambio y dos actualizaciones en el `unordered_map`.

T(n) = c₁ + c₂ + c₃

Como estas operaciones tienen un costo constante esperado:

**T(n) = O(1)**

### 3.2. Función subir()

Esta función compara un elemento con su padre y los intercambia cuando el elemento es menor.

En cada iteración se asciende un nivel del árbol.

La altura de un montículo binario con `n` elementos es:

h = ⌊log₂(n)⌋

Por lo tanto:

T(n) = c₁ + c₂ · ⌊log₂(n)⌋

**T(n) = O(log n)**

En el mejor caso, el elemento ya cumple la propiedad del montículo y no necesita intercambios.

### 3.3. Función bajar()

Esta función compara un nodo con sus hijos y lo intercambia con el menor cuando es necesario.

En cada iteración se desciende un nivel del árbol. Como máximo, se recorren los niveles correspondientes a la altura del montículo.

T(n) = c₁ + c₂ · ⌊log₂(n)⌋

**T(n) = O(log n)**

En el mejor caso, el nodo ya es menor que sus hijos y el ciclo termina inmediatamente.

### 3.4. Función insertar()

Para insertar un elemento se realizan las siguientes operaciones:

| Operación | Complejidad esperada |
|---|---|
| Agregar al final del vector | O(1) amortizada |
| Obtener la posición | O(1) |
| Registrar en la tabla hash | O(1) amortizada |
| Ejecutar subir() | O(log n) |

La complejidad total es:

T(n) = O(1) + O(1) + O(1) + O(log n)

El término dominante es O(log n).

**T(n) = O(log n) esperada amortizada**

### 3.5. Función eliminar()

La eliminación comienza localizando el elemento mediante la tabla hash. Posteriormente, se intercambia con el último elemento del vector, se elimina y se restablece la propiedad del montículo.

| Operación | Complejidad esperada |
|---|---|
| Buscar la posición del elemento | O(1) |
| Intercambiar con el último elemento | O(1) |
| Eliminar del vector | O(1) |
| Eliminar de la tabla hash | O(1) |
| Verificar la posición | O(1) |
| Ejecutar subir() o bajar() | O(log n) |

Por lo tanto:

T(n) = O(1) + O(1) + O(1) + O(1) + O(1) + O(log n)

**T(n) = O(log n) esperada**

Es importante destacar que únicamente se ejecuta una de las funciones de reorganización: `subir()` o `bajar()`.

### 3.6. Función obtenerMin()

El elemento mínimo siempre se encuentra en la primera posición del vector.

La función retorna directamente `heap[0]`, sin realizar búsquedas ni recorridos.

**T(n) = O(1)**

### 3.7. Función main()

La función principal ejecuta un ciclo que procesa las `q` consultas ingresadas.

Cada consulta puede realizar una inserción, una eliminación o una consulta del mínimo.

Considerando que el montículo puede contener como máximo `q` elementos:

T(q) = O(q · log q)

**La complejidad temporal total es O(q log q) esperada amortizada**, para q ≥ 2.

## 4. Resumen de complejidades

La siguiente tabla considera el comportamiento esperado de la tabla hash y el costo amortizado de las inserciones.

| Función | Mejor caso | Cota esperada general |
|---|---|---|
| intercambiar() | O(1) | O(1) |
| subir() | O(1) | O(log n) |
| bajar() | O(1) | O(log n) |
| insertar() | O(1) | O(log n) |
| eliminar() | O(1) | O(log n) |
| obtenerMin() | O(1) | O(1) |
| main() | O(q) | O(q log q) |

### 4.1. Consideraciones sobre el peor caso

Las operaciones de `unordered_map` tienen una complejidad constante esperada. Sin embargo, cuando se producen numerosas colisiones, una búsqueda o actualización puede alcanzar una complejidad de O(n).

Como las funciones `subir()` y `bajar()` realizan hasta O(log n) intercambios, su costo en condiciones desfavorables de hashing puede alcanzar una cota superior de O(n log n).

Adicionalmente, una inserción puede provocar una reasignación de memoria del vector o una reorganización de la tabla hash. Por ello, la complejidad O(log n) de la inserción corresponde a un análisis esperado amortizado y no constituye una garantía para cada operación individual.

## 5. Complejidad espacial

El vector almacena los elementos del montículo, mientras que la tabla hash almacena sus respectivas posiciones.

- Vector: O(N).
- Tabla hash: O(N).
- Variables auxiliares: O(1).

Donde `N` representa la máxima cantidad de elementos almacenados simultáneamente durante la ejecución.

S(N) = O(N) + O(N) + O(1)

**S(N) = O(N)**

En función del número total de consultas, la complejidad espacial también puede expresarse mediante la cota O(q).

La implementación no utiliza recursividad, por lo que no requiere espacio adicional para llamadas recursivas.

## 6. Pruebas realizadas

Se implementó un script en Python que compila automáticamente el programa en C++ y compara las salidas obtenidas con las salidas esperadas.

| Caso de prueba | Resultado |
|---|---|
| Ejemplo de HackerRank | Aprobado |
| Operaciones combinadas | Aprobado |
| Números negativos | Aprobado |
| Eliminación del último elemento | Aprobado |
| Inserción descendente | Aprobado |
| Eliminaciones consecutivas | Aprobado |

**Total de pruebas aprobadas: 6/6 (100 %).**

El programa compiló correctamente utilizando GCC 16.2.0 y el estándar C++17, sin errores ni advertencias en la ejecución final.

## 7. Conclusiones

La implementación de un montículo mínimo combinado con una tabla hash permite resolver eficientemente el problema QHEAP1.

El uso de la tabla hash evita realizar búsquedas lineales al eliminar elementos, mientras que la estructura del montículo permite mantener el elemento mínimo en la raíz.

La solución presenta una complejidad temporal total esperada amortizada de O(q log q) y una complejidad espacial de O(N).

Finalmente, las seis pruebas automatizadas realizadas localmente permitieron verificar el comportamiento correcto del algoritmo en diferentes escenarios.