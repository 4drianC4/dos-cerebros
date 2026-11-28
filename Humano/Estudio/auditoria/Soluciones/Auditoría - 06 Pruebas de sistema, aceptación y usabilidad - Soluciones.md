---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: soluciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat).md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md"]
tags: [dos-cerebros, ia, soluciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 06 Pruebas de sistema, aceptación y usabilidad · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad|Apunte]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad - Práctica|Práctica]]

### Solución P1
- **UAT:** usuarios finales comprueban que el sistema sirve para su trabajo.
- **Operativa:** administradores comprueban copias de seguridad, recuperación, mantenimiento.
- **Contractual:** se verifican los criterios del contrato.
- **Alfa:** usuarios o testers internos en las instalaciones del desarrollador.
- **Beta:** usuarios reales en su propio entorno, antes del lanzamiento.

### Solución P2
Efectividad: `4 / 5 = 80 %`. Eficiencia (tiempo medio de los exitosos): `(90 + 120 + 150 + 100) / 4 = 115 s`. Satisfacción 3,5/5 (70 %).
Uno de cada cinco no completa la tarea: hay que observar dónde se atascó; el tiempo es aceptable si la meta era < 2 min.

### Solución P3
- **Objetivo:** que un estudiante reserve un libro y una sala sin ayuda.
- **Usuarios:** 5 estudiantes de distintas carreras que usan la biblioteca y no conocen la app.
- **Tareas:** (1) buscar un libro por autor y reservarlo; (2) reservar una sala de estudio para mañana a las 10; (3) cancelar la reserva de la sala.
- **Métricas:** éxito por tarea, tiempo, errores, satisfacción (cuestionario SUS).
- **Registro:** grabación de pantalla y notas con el protocolo de pensar en voz alta; tabla de problemas con su gravedad.

### Solución P4
`1 − 0,69ⁿ`: 1 usuario ≈ **31 %**; 3 ≈ **67 %**; 5 ≈ **84 %**; 15 ≈ **99,6 %**.
Nielsen recomienda varias rondas con unos 5 usuarios, corrigiendo entre rondas, en lugar de una sola con 15.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat)]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
