---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: observaciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software.md", "Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS.md"]
tags: [dos-cerebros, ia, observaciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 03 Ciclo de vida y proceso de pruebas · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 03 Ciclo de vida y proceso de pruebas|Apunte]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 03 Ciclo de vida y proceso de pruebas - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 03 Ciclo de vida y proceso de pruebas - Soluciones|Soluciones]]

## Ideas clave
- El ciclo de vida (SDLC) organiza el desarrollo; las pruebas se integran en él. En el **modelo en V**, cada fase de desarrollo tiene su nivel de prueba: requisitos ↔ aceptación, diseño del sistema ↔ sistema, diseño de arquitectura ↔ integración, diseño detallado ↔ componente (unitaria).
- **Tipos de prueba:** funcional (qué hace), no funcional (cómo: rendimiento, seguridad, usabilidad), estructural (caja blanca), de confirmación (el defecto se corrigió) y de regresión (no se rompió nada más).
- **Proceso de pruebas:** planificación, monitoreo y control, análisis, diseño, implementación, ejecución y cierre.
- En **ágil**, las pruebas son continuas, automatizadas y responsabilidad de todo el equipo (TDD, integración continua).

## Confusiones y errores frecuentes
- Confundir **nivel** (unitaria, integración, sistema, aceptación) con **tipo** (funcional, rendimiento, regresión).
- Pensar que la regresión y la confirmación son lo mismo.
- Creer que en ágil no se planifican pruebas.

## Lo que el original deja flojo
El material presenta el proceso en lista; falta relacionar cada actividad con su producto (plan, condiciones, casos, procedimientos, informe).

## Conexiones
- Tema 02: probar pronto. Temas 04–05: técnicas para el diseño de casos.
- Tema 06: pruebas de sistema y aceptación en detalle.

## Autoevaluación rápida
1. ¿Con qué fase se corresponde la prueba de integración en el modelo en V?
2. ¿Qué diferencia hay entre regresión y confirmación?
3. Nombra las actividades del proceso de pruebas.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
