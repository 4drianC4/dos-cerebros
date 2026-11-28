---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms).md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 07 Algoritmos voraces · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 07 Algoritmos voraces|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 07 Algoritmos voraces - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 07 Algoritmos voraces - Práctica|Práctica]]

### Solución P1
- **Candidatos:** elementos disponibles.
- **Selección:** elige el candidato más prometedor.
- **Factibilidad:** comprueba que añadirlo no viola restricciones.
- **Solución:** decide si el conjunto ya es una solución completa.
- **Objetivo:** valor que se optimiza.

### Solución P2
a) 25 + 25 + 10 + 1 + 1 + 1 = 63 → **6 monedas** (óptimo con el sistema canónico).
b) Para 6: voraz 4 + 1 + 1 (3 monedas); óptimo 3 + 3 (**2 monedas**).

### Solución P3
Razones: A 6, B 5, C 4. Se toma A completo (10), B completo (20), y 20 de los 30 de C (2/3 · 120 = 80).
Valor **240**.

### Solución P4
Uniones: f5+e9 = 14; c12+b13 = 25; 14+d16 = 30; 25+30 = 55; a45+55 = 100.
Códigos (izq = 0): **a 0, c 100, b 101, f 1100, e 1101, d 111**.
Bits: 45·1 + (12+13+16)·3 + (5+9)·4 = 45 + 123 + 56 = **224**. (Con código fijo de 3 bits serían 300.)

### Solución P5
Ordenadas por fin, se toma la primera compatible con la anterior: (1,4) → (5,7) → (8,11) → (12,16). **4 actividades.**

### Solución P6
Por razón: A (10) + B (20) = 30; C ya no entra → valor **160**. Óptimo 0/1: B + C (peso 50) → **220**. Al no poder fraccionar, la elección local deja capacidad sin usar.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
