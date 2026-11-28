---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Teoria/10.2 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 11 Emparejamiento de cadenas y estructuras de texto

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Soluciones|Soluciones]]

## Problema
Encontrar todas las posiciones donde un **patrón** P (longitud m) aparece en un **texto** T (longitud n). Es lo que hace «buscar» en un editor.

| Algoritmo | Preproceso | Búsqueda | Idea |
|---|---|---|---|
| Ingenuo | — | O((n − m + 1)·m) | probar cada posición |
| Rabin-Karp | O(m) | O(n + m) promedio, O(n·m) peor | comparar hashes |
| Autómata finito | O(m·|Σ|) | O(n) | estados = prefijo reconocido |
| KMP | O(m) | O(n) | función de prefijos |

## Algoritmo ingenuo
Desliza el patrón de 1 en 1 y compara carácter a carácter. Peor caso: texto `aaaa…a` y patrón `aa…ab`: casi todas las posiciones coinciden hasta el último carácter.

## Rabin-Karp
Calcula un **hash** del patrón y de cada ventana de m caracteres del texto; solo compara carácter a carácter cuando los hashes coinciden. El hash de la ventana siguiente se obtiene en **O(1)** a partir del anterior (hash rodante), sin recorrer de nuevo la ventana. Puede haber **falsos positivos** (hashes iguales, cadenas distintas), por eso se verifica.

➕ Hash rodante con base d y módulo q (en clase q = 13):
`h(s+1) = (d·(h(s) − T[s]·d^{m−1}) + T[s+m]) mod q`.
Ejemplo con dígitos, d = 10, q = 13: ventana `31415` → 31415 mod 13 = **7**; la siguiente `14152` se obtiene del 7 sin recalcular todo.

## Autómata de emparejamiento
Se construye un autómata cuyos estados indican **cuántos caracteres del patrón ya coinciden**. Leer cada carácter del texto es una transición: O(n). Si un carácter no coincide, el autómata no vuelve al inicio sino al **prefijo más largo** que sigue siendo sufijo de lo leído. Ejemplo de clase: patrón `ababaca`.

## Knuth-Morris-Pratt (KMP)
Misma idea pero sin la tabla completa de transiciones: se «aplana» en una **función de prefijos** π de una dimensión: `π[q]` = longitud del prefijo propio más largo de `P[1..q]` que también es sufijo.
➕ Para `ababaca`: π = 0, 0, 1, 2, 3, 0, 1.
Ante un fallo, el patrón salta usando π en vez de retroceder en el texto: O(n + m).

> [!warning] Corrección
> El apunte justifica KMP con «pocas palabras tienen más de 23 caracteres diferentes». La ventaja de KMP no depende del alfabeto: viene de **no volver atrás en el texto** gracias a π, y su preproceso es O(m) en lugar de O(m·|Σ|) del autómata.

## Distancia de edición (Levenshtein)
Mínimo número de **inserciones, eliminaciones y sustituciones** para convertir una cadena en otra. Programación dinámica O(m·n):
`D[i][j] = min(D[i−1][j] + 1, D[i][j−1] + 1, D[i−1][j−1] + (a_i ≠ b_j))`, con `D[i][0] = i`, `D[0][j] = j`.
Ejemplo de clase: `amorosa` → `morosa` = **1** (eliminar la «a» inicial). Se compara prefijo contra prefijo (amor vs moro, amo vs mor…), que son los subproblemas.
➕ `gato` → `pato` = 1; `casa` → `calle` = 3.
**Needleman-Wunsch** (el apunte escribe «Neddleman»): alineamiento global de secuencias (ADN, proteínas) con puntajes de coincidencia, desajuste y huecos; misma estructura de PD.

## Prefijos, sufijos y árboles de cadenas
- **Prefijo:** inicio de la cadena (`ca`, `cas` de `casa`). **Sufijo:** final (`sa`, `asa`).
- **TRIE** (de re*trie*val): árbol donde cada arista es un carácter y las palabras que comparten prefijo comparten camino. Buscar una palabra cuesta **O(m)**, sin importar cuántas palabras haya. Usos: autocompletado, diccionarios, índices.
- **Suffix tree:** TRIE compacto de **todos los sufijos** de un texto. Permite saber si P aparece en T en **O(m)** tras construirlo (O(n) con Ukkonen ➕). Usos: subcadena repetida más larga, bioinformática.
- **Variantes:** TRIE compacto (Patricia/radix: une cadenas de nodos con un solo hijo) y **arreglo de sufijos** (sufijos ordenados; menos memoria, búsqueda binaria O(m log n)).

➕ TRIE para {casa, caso, cama}: `c → a → {s → {a, o}, m → a}`.

## Subsecuencia en matriz (mapa conceptual)
El mapa de cadenas incluye un ejercicio de buscar la subsecuencia (6 elementos) en una matriz 4×4; se resuelve con la variante en matriz de la LIS (tema 08).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Teoria/10.2 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
