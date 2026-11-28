---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 05 Búsqueda exhaustiva y backtracking · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 05 Búsqueda exhaustiva y backtracking|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones|Soluciones]]

## Ideas clave
- **Fuerza bruta:** generar todas las soluciones candidatas y comprobar cada una. Siempre encuentra la respuesta, pero el espacio suele ser exponencial (`2ⁿ` subconjuntos, `n!` permutaciones).
- **Backtracking:** construir la solución por partes en un árbol de estados y **abandonar una rama** en cuanto viola una restricción (poda por factibilidad).
- **Ramificación y poda** añade una cota: si una rama no puede mejorar la mejor solución conocida, se descarta.
- El peor caso sigue siendo exponencial; la ganancia está en cuántas ramas se podan en la práctica.

## Confusiones y errores frecuentes
- Pensar que backtracking es polinomial porque «poda»: la poda no cambia el peor caso.
- Comprobar la factibilidad solo en las hojas: eso es fuerza bruta disfrazada.
- Olvidar deshacer el cambio al volver (marcar y desmarcar).

## Lo que el original deja flojo
Los apuntes describen la idea y el costo, pero no tienen un ejemplo de poda explicada nodo a nodo. Las 4 reinas y la suma de subconjuntos lo cubren aquí.

## Conexiones
- Tema 07 y 08: cuando hay propiedad voraz o subestructura óptima con solapamiento, se evita la búsqueda exhaustiva.
- Tema 12: la ramificación y poda se usa para programación lineal entera.

## Autoevaluación rápida
1. ¿Qué hace que un nodo del árbol se pode?
2. ¿Cuántos candidatos revisa la fuerza bruta para subconjuntos de 20 elementos?
3. ¿Qué diferencia hay entre backtracking y ramificación y poda?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
