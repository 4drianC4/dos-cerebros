---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat).md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 06 Pruebas de sistema, aceptación y usabilidad

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad - Soluciones|Soluciones]]

## Pruebas de sistema y de aceptación
- **Alfa:** las hace el equipo de desarrollo o testers **internamente**, en el entorno del desarrollador.
- **Beta:** las hacen **usuarios reales** en su **entorno real** antes del lanzamiento general.
- **De aceptación (UAT):** el cliente verifica que el sistema cumple los requisitos para **aceptar la entrega** (➕ según criterios de aceptación acordados, a menudo escritos como escenarios *Dado–Cuando–Entonces*).

**No funcionales:** se centran en **atributos de calidad** (rendimiento, seguridad, usabilidad). Las pruebas de **carga** (comportamiento con la carga esperada) y **estrés** (más allá del límite, hasta romper) se aplican sobre todo a sistemas web.

> [!warning] Corrección
> El apunte dice que las pruebas no funcionales «se centran en las funcionalidades». Es al revés: las **funcionales** verifican qué hace el sistema; las **no funcionales**, cómo lo hace.

## Pruebas de usabilidad
Categoría de casos de prueba del sistema que encuentra **problemas de factor humano**. Hoy el software se diseña para un mercado masivo, así que los factores humanos son críticos. Son pruebas de **caja negra**: deben descubrir problemas causados por defectos de diseño o de ergonomía del software.

### Preguntas para derivar pruebas
- ¿Cada interfaz se adapta a la educación y a las presiones del entorno del usuario final?
- ¿Las salidas son significativas y respetuosas?
- ¿Los diagnósticos y mensajes de error son sencillos?
- ¿El conjunto de interfaces tiene integridad conceptual, coherencia y sintaxis uniforme?

### Cómo se hacen
- Van **más allá de recopilar opiniones**.
- Plan con **ejercicios prácticos reales y repetibles** (**escenarios**) que representen todos los aspectos del software.
- **Observar, grabar y tomar notas**; aplicar **cuestionarios**.

➕ Métricas: tasa de éxito de la tarea, tiempo por tarea, número de errores, clics, satisfacción (cuestionario **SUS**, escala de 0 a 100; más de 68 se considera por encima del promedio). Técnica de «pensar en voz alta».

### Selección de usuarios
- Un protocolo completo implica **varias pruebas** con los mismos usuarios y con muchos usuarios distintos.
- Todo sistema nuevo requiere **tiempo de aprendizaje**; si sigue estándares conocidos, se aprende rápido; si no, no será usable.
- Mercado general: usuarios **al azar** (**pruebas de pasillo**, *hallway testing*).
- Software para un dominio específico: usuarios que **conozcan el tema**.

### ¿Cuántos usuarios? ➕
(El apunte deja la pregunta abierta.) Nielsen y Landauer mostraron que **unas 5 personas** descubren cerca del 85 % de los problemas de usabilidad de una ronda; es mejor hacer **varias rondas pequeñas** iterando el diseño que una grande. Para métricas cuantitativas comparables se necesitan más (20 o más).

## ➕ Escenario de ejemplo
Sistema de matrículas: «Inscríbete en Cálculo II, paralelo 3, y descarga tu comprobante». Registrar si lo logra, en cuánto tiempo, dónde se equivoca y qué comenta.

## Relación con IHC
Las pruebas de usabilidad son la **fase de evaluación** del diseño centrado en el usuario (ver [[Humano/Estudio/ihc/Apuntes/IHC - 05 Diseño centrado en el usuario y evaluación|IHC: diseño centrado en el usuario]]).

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat)]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
