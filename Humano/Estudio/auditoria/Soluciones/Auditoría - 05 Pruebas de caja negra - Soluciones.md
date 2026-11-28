---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: soluciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto.md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md"]
tags: [dos-cerebros, ia, soluciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 05 Pruebas de caja negra · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 05 Pruebas de caja negra|Apunte]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 05 Pruebas de caja negra - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 05 Pruebas de caja negra - Práctica|Práctica]]

### Solución P1

| Clase | Tipo | Representante |
|---|---|---|
| 18 ≤ edad ≤ 65 | válida | 30 |
| edad < 18 | inválida | 10 |
| edad > 65 | inválida | 80 |
| no entera (decimal) | inválida | 20,5 |
| no numérica | inválida | «abc» |
| vacía | inválida | «» |

### Solución P2
- 2 valores: **17, 18, 65, 66**.
- 3 valores: **17, 18, 19, 64, 65, 66**.

### Solución P3
Particiones: longitud < 8 (inválida), 8–16 (válida), > 16 (inválida); con dígito (válida), sin dígito (inválida).
Casos: `abc1234` (7, inválida) · `abcd1234` (8, válida) · `abcdefghijklmn12` (16, válida) · `abcdefghijklmno12` (17, inválida) · `abcdefghij` (10 sin dígito, inválida). Cada caso inválido tiene **una sola** causa de invalidez.

### Solución P4

| Regla | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Ingresos ≥ 3 000 | S | S | N | N |
| Deudas en mora | N | S | N | S |
| **Aprobar** | ✔ | | | |
| **Revisión** | | ✔ | | |
| **Rechazar** | | | ✔ | ✔ |
Simplificada: las reglas 3 y 4 se unen en «ingresos < 3 000 → rechazar» (la mora no importa): 3 reglas, 3 casos de prueba.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
