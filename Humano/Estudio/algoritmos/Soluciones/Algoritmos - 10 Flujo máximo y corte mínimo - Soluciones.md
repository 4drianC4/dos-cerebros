---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 10 Flujo máximo y corte mínimo · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 10 Flujo máximo y corte mínimo|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 10 Flujo máximo y corte mínimo - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 10 Flujo máximo y corte mínimo - Práctica|Práctica]]

### Solución P1
- **Red de flujo:** grafo dirigido con capacidad `c(u,v) ≥ 0`, fuente `s` y sumidero `t`.
- **Flujo factible:** `0 ≤ f(u,v) ≤ c(u,v)` y, en cada nodo distinto de `s` y `t`, lo que entra = lo que sale.
- **Red residual:** capacidad restante `c − f` hacia adelante y `f` hacia atrás.
- **Corte:** partición `(S, T)` con `s ∈ S`, `t ∈ T`; su capacidad es la suma de `c(u,v)` con `u ∈ S`, `v ∈ T`.

### Solución P2
- s→a→t: 5 (satura a→t).
- s→b→t: 5 (satura s→b).
- s→a→b→t: 5 (satura b→t).
Flujo máximo **15**. No queda camino de `s` a `t` en la residual.

### Solución P3
`S = {s, a, b}`, `T = {t}`: capacidad a→t + b→t = 5 + 10 = **15** = flujo máximo. ✔ (El corte `{s}` vale 15 también: s→a 10 + s→b 5.)

### Solución P4
Tras 10 por s→a→b→t: s→a saturado (residual 0, retroceso 10), a→b residual 5 (retroceso 10), b→t saturado (retroceso 10).
Camino de aumento: s→b→a (usando el **retroceso** b→a)→t con cuello `min(5, 10, 5) = 5`. Total 15. El retroceso «desvía» 5 unidades que iban por a→b para que salgan por a→t.

### Solución P5
Fuente → cada trabajador (cap. 1); trabajador → tarea permitida (cap. 1); cada tarea → sumidero (cap. 1).
Flujo máximo 3: **2–x, 1–y, 3–z**.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
