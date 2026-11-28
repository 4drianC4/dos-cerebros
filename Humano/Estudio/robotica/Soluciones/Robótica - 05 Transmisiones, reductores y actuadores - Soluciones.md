---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: soluciones
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, soluciones, robotica]
---
# Robótica · 05 Transmisiones, reductores y actuadores · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 05 Transmisiones, reductores y actuadores|Apunte]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 05 Transmisiones, reductores y actuadores - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 05 Transmisiones, reductores y actuadores - Práctica|Práctica]]

### Solución P1
Velocidad: `3000 / 100 = ` **30 rpm**. Par: `0,5 · 100 · 0,9 = ` **45 N·m**.

### Solución P2
a) neumático · b) hidráulico · c) eléctrico (servomotores) · d) eléctrico (limpio, preciso, silencioso).

### Solución P3

| | Neumático | Hidráulico | Eléctrico |
|---|---|---|---|
| Fuerza | baja–media | muy alta | media |
| Precisión | baja | media–alta | alta |
| Velocidad | alta | media | alta |
| Costo | bajo | alto | medio |
| Limpieza | buena (aire) | mala (fugas de aceite) | muy buena |

### Solución P4
- 50:1 → 60 rpm, `2 · 50 · 0,85 = 85 N·m`.
- 100:1 → 30 rpm, 170 N·m.
- 160:1 → 18,75 rpm, 272 N·m.
Solo 160:1 baja a ≈ 20 rpm o menos; da par de sobra (272 ≥ 40). Con 100:1 sobraría par, pero la velocidad (30 rpm) supera la pedida y habría que limitarla con el control. **Elijo 160:1** (o 100:1 limitando velocidad si se necesita más rapidez en otros movimientos).

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
