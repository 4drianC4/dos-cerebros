---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria.md", "Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 07 Auditoría de sistemas de información

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 07 Auditoría de sistemas de información - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 07 Auditoría de sistemas de información - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 07 Auditoría de sistemas de información - Soluciones|Soluciones]]

## Qué es
La **auditoría de sistemas de información (ASI)** es el examen **independiente y objetivo** de los sistemas, procesos y controles de TI para emitir una **opinión** sobre si protegen los activos, mantienen la integridad de los datos, cumplen normas y apoyan los objetivos de la organización ➕.

Temario de la materia: introducción, **tipos** de auditoría, **ética profesional**, campo de acción, estructura y **metodología** de la ASI, **control interno informático** y **COBIT**, técnicas y herramientas.

## ➕ Tipos de auditoría
Interna (personal de la organización) o externa (independiente); financiera, operativa, de cumplimiento, informática (de seguridad, de bases de datos, de desarrollo, de redes, de cumplimiento de licencias).

## Metodología: tres etapas
1. **Planificación:** conocer la organización, definir **objetivos**, alcance, riesgos, recursos y cronograma; programa de auditoría.
2. **Ejecución:** aplicar pruebas y técnicas, **recopilar y analizar** evidencia, documentar hallazgos en papeles de trabajo.
3. **Dictamen:** **informe** con hallazgos (condición, criterio, causa, efecto ➕), conclusiones y **recomendaciones**.
Técnicas y herramientas: recopilación de información, análisis y presentación del informe.

## Redacción de objetivos
Los objetivos de una ASI empiezan con **un verbo de evaluación**: evaluar, auditar, comprobar, probar, analizar, identificar, promover, proponer, clasificar, examinar.
**No** se usan verbos de **desarrollo u operación**: implementar, automatizar, modificar, adiestrar, mantener (el auditor no construye ni opera el sistema que evalúa: perdería independencia).

| Válido | No válido |
|---|---|
| «Evaluar los controles de acceso al sistema de ventas» | «Implementar un sistema de control de acceso» |
| «Identificar riesgos en el respaldo de la base de datos» | «Mantener las copias de seguridad» |

## Recopilación de información
- **Encuestas:** **entrevistas** (preguntas abiertas, cara a cara) y **cuestionarios** (preguntas cerradas, muchos encuestados).
- **Inventarios:** por ejemplo de personal, con campos código, apellido, nombre, sueldo, cargo y fecha de ingreso; también de hardware, software y licencias.
- **Listas de verificación** (*checklists*) y **matrices de evaluación** (rúbricas).
- ➕ Observación directa, revisión documental, pruebas de cumplimiento y sustantivas, herramientas CAAT (análisis de datos asistido por computadora, como ACL o IDEA).

## Representación de la información
- **Matriz FODA:** fortalezas y debilidades (internas), oportunidades y amenazas (externas).
- **Roseta** (gráfico radial de puntajes por criterio).
- **Árbol de problemas** y **diagrama de pez (Ishikawa)** para causas.
- Cuadros estadísticos: barras, tortas.

➕ **FODA de ejemplo** (sistema de inventarios de una farmacia):

| | Positivo | Negativo |
|---|---|---|
| Interno | F: base de datos centralizada | D: sin respaldo automático |
| Externo | O: nuevas normas de trazabilidad de medicamentos | A: ataques de ransomware |

## ➕ Control interno informático y COBIT
- **Control interno:** políticas y procedimientos para asegurar que los objetivos se cumplan y los riesgos se mitiguen. Tipos: **preventivos** (contraseñas, segregación de funciones), **detectivos** (registros de auditoría, conciliaciones) y **correctivos** (restauración de copias).
- **COBIT** (ISACA): marco de **gobierno y gestión de TI**; organiza objetivos de control en dominios (en COBIT 2019: Evaluar-Dirigir-Monitorear, Alinear-Planificar-Organizar, Construir-Adquirir-Implementar, Entregar-Dar servicio-Soporte, Monitorear-Evaluar-Valorar). El auditor lo usa como **criterio** para evaluar los controles.
- Otros marcos: ISO/IEC 27001 (seguridad de la información), ITIL (servicios de TI).

## ➕ Ética del auditor
Independencia, objetividad, confidencialidad, competencia profesional y debido cuidado (Código de Ética de ISACA).

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
