---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 13 Geometría computacional

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 13 Geometría computacional - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 13 Geometría computacional - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 13 Geometría computacional - Soluciones|Soluciones]]

## Qué estudia
Algoritmos para problemas geométricos: puntos, segmentos, polígonos. El **punto** es el elemento básico; todo depende del espacio y de las dimensiones (2D en el curso).

## Puntos y orientación
- **Traslación y rotación:** rotar un punto (x, y) un ángulo θ respecto al origen: `x' = x cos θ − y sin θ`, `y' = x sin θ + y cos θ` ➕.
- **Producto cruzado** de `p1 = (x1, y1)` y `p2 = (x2, y2)` (vectores desde el origen): `p1 × p2 = x1·y2 − x2·y1`.

| Signo | Significado (convención de clase) |
|---|---|
| > 0 | p1 está en sentido **horario** respecto de p2 |
| = 0 | colineales (mismo sentido u opuesto) |
| < 0 | p1 está en sentido **antihorario** respecto de p2 |

➕ **Giro de tres puntos** `orient(a, b, c) = (b − a) × (c − a)`: > 0 giro a la izquierda (antihorario), < 0 a la derecha, = 0 colineales. Es la operación base de casi todos los algoritmos y evita divisiones (sin errores por pendientes infinitas).

## Segmentos y rectas
- **Segmento:** porción de recta entre dos puntos; si tiene dirección (de p1 a p2) es un segmento dirigido o vector.
- Dos **rectas** que no son paralelas ni coincidentes se cortan en exactamente un punto.
- ➕ **¿Se intersecan dos segmentos?** p1p2 y p3p4 se cortan si cada uno «separa» los extremos del otro: `orient(p1,p2,p3)` y `orient(p1,p2,p4)` tienen signos opuestos, y lo mismo con p3p4; los casos colineales se resuelven comprobando si el punto está dentro del rectángulo del segmento.

## Triángulos, círculos y cuadriláteros ➕
- Área de un triángulo: `|orient(a, b, c)| / 2`.
- Cuadriláteros: cuadrado, rectángulo, rombo, romboide, trapecio, trapezoide.

## Polígonos
- **Convexo:** todos sus ángulos interiores son **menores de 180°**; el segmento entre dos puntos interiores queda dentro.
- **Cóncavo:** al menos un ángulo interior es **mayor de 180°**.

> [!warning] Corrección
> El apunte dice «los polígonos cóncavos siempre son mayores a 180°»: basta **un** ángulo interior mayor de 180° para ser cóncavo; los demás pueden ser menores. Y en un convexo **todo** punto del segmento que une dos puntos internos está dentro (la frase marcada «estudiar» del original).

➕ **Área (fórmula del lazo / shoelace):** `A = ½ |Σ (xᵢ·yᵢ₊₁ − xᵢ₊₁·yᵢ)|`.
➕ **Punto en polígono:** lanzar un rayo desde el punto y contar cruces con los lados: impar = dentro.

## Envolvente convexa (convex hull)
El menor polígono convexo que contiene todos los puntos (como una liga elástica alrededor de clavos).

### Graham scan
1. Elegir el punto más bajo (y, si empata, el más a la izquierda) como pivote.
2. Ordenar los demás por **ángulo polar** respecto al pivote.
3. Recorrerlos con una **pila**: mientras los dos últimos de la pila y el nuevo punto **no** formen un giro a la izquierda, sacar el último.
4. Lo que queda en la pila es la envolvente.
Complejidad **O(n log n)** (dominada por el ordenamiento).

➕ Otros: Jarvis march o envoltura de regalo (O(n·h), h = puntos de la envolvente), Andrew monotone chain (O(n log n)).

## Aplicaciones
Gráficos por computadora, videojuegos (colisiones), SIG y mapas, robótica (planificación de trayectorias), diseño asistido (CAD).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
