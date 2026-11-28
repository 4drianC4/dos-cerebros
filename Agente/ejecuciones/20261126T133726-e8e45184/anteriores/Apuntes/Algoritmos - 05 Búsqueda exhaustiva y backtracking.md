---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 05 Búsqueda exhaustiva y backtracking

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones|Soluciones]]

## Idea
Explorar **todo** el espacio de soluciones posibles para encontrar la respuesta o el óptimo. Es la estrategia más directa y segura: como buscar algo perdido revisando cada centímetro de la habitación.

## Fuerza bruta
Genera y evalúa todas las combinaciones sin descartar nada. Ejemplo: un candado de 3 dígitos se abre probando 000…999 (1000 intentos en el peor caso).

## Backtracking (vuelta atrás)
Optimiza la fuerza bruta: construye la solución **paso a paso** y, si una solución parcial ya no puede llevar a una válida, **poda** esa rama y retrocede a la última decisión. Ejemplos: Sudoku, laberintos, N reinas.

➕ Esquema general:
```
backtrack(parcial):
   si es solución completa: registrar / retornar
   para cada opción posible:
      si es válida(parcial + opción):
         backtrack(parcial + opción)      // si falla, se prueba la siguiente
```

## El costo
**Suma de subconjuntos:** dada una lista de N números, ¿hay un subconjunto que sume X? Por fuerza bruta hay **2^N** subconjuntos: con N = 30 son más de mil millones. El tiempo crece exponencialmente.

➕ Con backtracking y poda (por ejemplo, ordenar y cortar cuando la suma parcial supera X) se recorren muchos menos nodos en la práctica, aunque el peor caso sigue siendo exponencial.

➕ Otros espacios típicos: permutaciones (n!), combinaciones C(n, k), asignaciones con k valores por variable (kⁿ).

## ¿Cuándo conviene?
- Datos **desordenados** sin estructura: revisar todo es la única forma de garantizar si un dato está o no (respuesta de clase).
- ➕ Instancias pequeñas, donde 2ⁿ o n! sigue siendo manejable.
- ➕ Para verificar otros algoritmos más rápidos (comparar resultados).
- ➕ Problemas sin estructura aprovechable (sin subestructura óptima ni elección voraz segura).

## ➕ Ejemplo: N reinas (N = 4)
Colocar una reina por fila; si la nueva reina está atacada (misma columna o diagonal), se prueba la siguiente columna; si ninguna sirve, se retrocede a la fila anterior. Solución: columnas (2, 4, 1, 3).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
