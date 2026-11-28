---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: soluciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software.md", "Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS.md"]
tags: [dos-cerebros, ia, soluciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 03 Ciclo de vida y proceso de pruebas · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 03 Ciclo de vida y proceso de pruebas|Apunte]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 03 Ciclo de vida y proceso de pruebas - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 03 Ciclo de vida y proceso de pruebas - Práctica|Práctica]]

### Solución P1

| Desarrollo (lado izquierdo) | Prueba (lado derecho) |
|---|---|
| Requisitos de usuario | Aceptación |
| Especificación del sistema | Sistema |
| Diseño de arquitectura | Integración |
| Diseño detallado / codificación | Componente (unitaria) |
Los casos de cada nivel se diseñan en cuanto termina la fase de la izquierda.

### Solución P2
a) componente · funcional · b) integración · funcional · c) sistema · no funcional (rendimiento) · d) aceptación · funcional · e) el nivel donde estaba el defecto · confirmación + regresión.

### Solución P3
Planificación → plan de pruebas · análisis → condiciones de prueba (qué probar) · diseño → casos de prueba · implementación → procedimientos, datos y entorno · ejecución → resultados y reportes de defectos · cierre → informe final y lecciones aprendidas.

### Solución P4
En Scrum las pruebas ocurren **dentro** de cada sprint, son automatizadas y continuas, y el equipo completo es responsable; en cascada se concentran en una fase al final. **TDD:** escribir primero una prueba que falla, luego el código mínimo que la hace pasar y después refactorizar (rojo → verde → refactor).

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
