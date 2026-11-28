---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: soluciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md"]
tags: [dos-cerebros, ia, soluciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 04 Pruebas de caja blanca y complejidad ciclomática · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática|Apunte]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Práctica|Práctica]]

### Solución P1
- **Sentencias:** 1 caso (`a = 1, b = 1`).
- **Decisiones:** 2 casos (uno verdadero `a = 1, b = 1`; uno falso `a = −1, b = 1`).
- **Condiciones:** que cada condición tome ambos valores: `(a = 1, b = −1)` y `(a = −1, b = 1)` bastan (¡pero ninguno hace verdadera la decisión!). Por eso existe la cobertura **decisión/condición**: añadir `(a = 1, b = 1)`.

### Solución P2
Decisiones: `a > b` (2), `a > 0` (3), `b == 0` (7) → `P = 3`.
- `V(G) = P + 1 = 4`.
- Nodos: 1, 2, 3, 4, 7, 7′ (imprimir), 8 (unión), 9 → `N = 8`. Aristas: 1→2, 2→3, 2→7, 3→4, 4→3, 3→8, 7→7′, 7→8, 7′→8, 8→9 → `A = 10`. `V(G) = 10 − 8 + 2 = 4`.
- Regiones: 3 internas (bucle, `if` interno, `if` externo) + exterior = 4.

### Solución P3

| Camino | Entrada | Esperado |
|---|---|---|
| 1-2-7-8-9 (`a ≤ b`, `b ≠ 0`) | a = 1, b = 2 | imprime 1 |
| 1-2-7-7′-8-9 (`a ≤ b`, `b = 0`) | a = −1, b = 0 | «cero», luego −1 |
| 1-2-3-8-9 (`a > b`, no entra) | a = −1, b = −2 | imprime −1 |
| 1-2-3-4-3-8-9 (entra al bucle) | a = 5, b = 2 | imprime −1 |

### Solución P4
Con `a > b` y `b ≤ 0` y `a > 0` (por ejemplo `a = 5, b = −1`), `a = a − b` **aumenta** `a` y el bucle no termina (con `b = 0`, `a` no cambia).
La cobertura de caminos básicos no obliga a elegir `b ≤ 0` con `a > 0`; solo la detecta quien analiza las condiciones del bucle o combina valores límite (`b = 0`, `b < 0`) con caja blanca. Es un ejemplo del principio «la prueba muestra presencia, no ausencia».

### Solución P5
Condiciones simples: `x > 0`, `y > 0`, `z == 1` → `P = 3` → **`V(G) = 4`**.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
