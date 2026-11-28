---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: practica
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, practica, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 03 Valores y tipos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 03 Valores y tipos|Apunte]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 03 Valores y tipos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 03 Valores y tipos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Cardinalidades
Con `Talla = {S, M, L, XL}` y `Bool = {V, F}`: (a) `#(Talla × Bool)`; (b) `#(Talla + Bool)`; (c) `#(Bool → Talla)`; (d) `#(Talla → Bool)`.
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 03 Valores y tipos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Representar declaraciones
Escribe el tipo formal: (a) `struct Fecha { int d, m, a; };` (b) `int notas[30];` (c) una variante que es un número entero o un mensaje de error de texto.
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 03 Valores y tipos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Primera clase
¿Las funciones son valores de primera clase en C, Python y Haskell? Justifica con lo que cada lenguaje permite hacer.
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 03 Valores y tipos - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Politipos
Da el politipo de: (a) `id x = x`; (b) `fst (x, y) = x`; (c) `length`; (d) `map`. Explica por qué `(+)` no es un politipo sin restricciones.
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 03 Valores y tipos - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
