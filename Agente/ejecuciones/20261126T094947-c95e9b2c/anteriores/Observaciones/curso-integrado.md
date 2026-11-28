---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: observaciones
ejecucion: 20261120T181713-f5e7066b
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software.md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría.md", "Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat).md"]
tags: [dos-cerebros, ia, observaciones]
---
# Evaluación y Auditoría: observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/auditoria/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/auditoria/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/auditoria/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/auditoria/Soluciones/curso-integrado|Soluciones]]

## Notas vacías
[[Humano/Materias/Apuntes Evaluación y Auditoría/2.2 Tecnicas de prueba de software]], [[Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto]] y [[Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS]] solo tienen fecha o están vacías. Control interno y COBIT aparecen solo en el temario.

## Posibles errores o imprecisiones (Propuesta de IA pendiente de contrastar)
- **Principios de pruebas:** la lista salta del 5 al 7; falta «falacia de la ausencia de errores».
- **McCabe:** `V(G) = Reg + 1` depende de si se cuenta la región exterior; con ella, V(G) = regiones.
- «particiones **por equipo**» → particiones de **equivalencia**.
- «pruebas no funcionales se centran en las funcionalidades» → contradicción; se centran en atributos como rendimiento o seguridad.
- La norma ISO/IEC 9126 está sustituida por ISO/IEC 25010.
- Terminología defecto/falta/falla difiere de ISTQB; aprender ambas y aclarar con el docente cuál se evalúa.
- Big O como «regla» de medición de complejidad mezcla complejidad computacional con complejidad estructural (McCabe).

## Pautas
1. Practicar grafos de flujo y V(G) con las tres fórmulas; deben coincidir.
2. Para cada requisito, derivar clases de equivalencia y valores límite.
3. Redactar objetivos de auditoría con verbos permitidos.
4. Conectar con IHC: las pruebas de usabilidad evalúan lo diseñado con DCU ([[Humano/Estudio/ihc/00 - Mapa de estudio|IHC]]).

## Fuentes registradas

- [[Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat)]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
