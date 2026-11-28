---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: soluciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2.md"]
tags: [dos-cerebros, ia, soluciones, simulacion]
---
# Simulación de Sistemas · 06 Monte Carlo y modelos de aplicación · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 06 Monte Carlo y modelos de aplicación|Apunte]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 06 Monte Carlo y modelos de aplicación - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 06 Monte Carlo y modelos de aplicación - Práctica|Práctica]]

### Solución P1
`π ≈ 4 · 157/200 = ` **3,14**. Para reducir el error a la mitad hacen falta **4 veces** más puntos (800).

### Solución P2
Con `L = d`: `P = 2/π` → `π ≈ 2 · 100 / 64 = ` **3,125**.

### Solución P3
`ρ = 4/6 ≈ 0,667`. `L = 0,667/0,333 = ` **2 clientes**. `Lq = 0,444/0,333 ≈ ` **1,33**. `W = 1/(6 − 4) = ` **0,5 h** (30 min). `Wq = 0,667/2 ≈ ` **0,33 h** (20 min).

### Solución P4

| Día | Inicial | R | Demanda | Final | Faltante | ¿Pide? |
|---|---|---|---|---|---|---|
| 1 | 3 | 0,15 | 0 | 3 | 0 | no |
| 2 | 3 | 0,62 | 1 | 2 | 0 | no |
| 3 | 2 | 0,91 | 2 | 0 | 0 | sí |
| 4 | 3 | 0,48 | 1 | 2 | 0 | no |
| 5 | 2 | 0,77 | 2 | 0 | 0 | sí |
Sin faltantes en estos 5 días; se piden dos veces. Con más réplicas se estimaría la probabilidad de faltante.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
