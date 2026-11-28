---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software.md", "Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 03 Ciclo de vida y proceso de pruebas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 03 Ciclo de vida y proceso de pruebas - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 03 Ciclo de vida y proceso de pruebas - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 03 Ciclo de vida y proceso de pruebas - Soluciones|Soluciones]]

## Ciclo de vida del desarrollo (SDLC)
1. Captura y análisis de **requerimientos**.
2. **Diseño:** modelos y decisiones de ingeniería.
3. **Codificación** o implementación.
4. **Pruebas:** verificación y validación.
5. **Soporte y mantenimiento.**

## Modelos de ciclo de vida y dónde se prueba

| Modelo | Idea | Pruebas |
|---|---|---|
| **Cascada** | fases secuenciales | al final, en «integración y pruebas»: los defectos se descubren tarde |
| **Espiral** | ciclos con prototipos y análisis de riesgos; cada vuelta termina un prototipo | evaluación y refinamiento en cada ciclo |
| **Modelo en V** | cada fase de desarrollo tiene su nivel de prueba | planificadas desde el inicio |
| **Ágil** | iteraciones cortas | continuas, automatizadas |

### Modelo en V
La rama izquierda desciende (**top-down**) del requisito al diseño detallado; la derecha asciende (**bottom-up**) de las pruebas unitarias a la aceptación. **Toda revisión de documentos de la rama izquierda es una prueba estática.**
➕ Correspondencias:

| Desarrollo | Prueba |
|---|---|
| Requisitos de usuario | aceptación |
| Especificación del sistema | sistema |
| Diseño arquitectónico | integración |
| Diseño detallado | unitarias |
| Codificación (vértice) | |

## Tipos de pruebas
- **Por nivel:** unitarias, integración, sistema, aceptación.
- **Por objetivo:** **funcionales** (qué hace) y **no funcionales** (cómo lo hace: rendimiento, carga y estrés, usabilidad, compatibilidad, disponibilidad, seguridad).
- **Estáticas** (sin ejecutar: revisiones, inspecciones, análisis estático de código) y **dinámicas** (ejecutando).
- **Por conocimiento del código:** caja blanca (tema 04) y caja negra (tema 05).
- ➕ **Regresión:** volver a probar lo que funcionaba tras un cambio. **Retesting:** confirmar que un defecto corregido ya no aparece.

## Proceso de pruebas
1. **Plan de pruebas:** alcance, tiempo, personas, software y recursos, criterios de entrada y salida.
2. **Diseño de casos:** entradas, salidas esperadas (y luego reales).
3. **Preparar el entorno** de pruebas (datos, configuración).
4. **Ejecución** sistemática.
5. **Gestión de defectos:** registrar, priorizar, asignar, seguir.
6. **Retesting y regresión.**
7. **Informe:** métricas, defectos encontrados, interpretación.
8. **Cierre** de pruebas y **entrega del informe**.

➕ **Plantilla mínima de plan** (IEEE 829 / ISO 29119): identificador, alcance (qué se prueba y qué no), estrategia y niveles, criterios de aprobación, entregables, entorno, cronograma, responsables, riesgos.

➕ **Reporte de defecto:** título, pasos para reproducir, resultado esperado, resultado real, severidad, prioridad, evidencia (captura), entorno.

## Pruebas en metodologías ágiles
El testing es parte de cada iteración. **Pruebas unitarias:** la **mínima cantidad** de pruebas que cubra **todas las rutas** de ejecución de la unidad; **aisladas** (independientes entre sí), **automatizadas** y **fáciles de mantener**.
➕ Prácticas: TDD (escribir la prueba antes del código), integración continua, pirámide de pruebas (muchas unitarias, menos de integración, pocas de interfaz).

## Pensamiento crítico
Habilidad para **analizar, evaluar y cuestionar** información y argumentos, evaluar la validez de las evidencias y sacar conclusiones fundamentadas: es la actitud básica del tester.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
