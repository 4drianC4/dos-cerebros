---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: taller-grado-2
tipo: soluciones
ejecucion: 20261126T135532-3e67bb44
fuentes: ["Humano/Materias/Taller de Grado 2/Tercera Clase.md"]
tags: [dos-cerebros, ia, soluciones, taller-grado-2]
---
# Taller de Grado 2 · 03 Ruta tecnológica, documentación y avances · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/taller-grado-2/Taller de Grado 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/taller-grado-2/Apuntes/Taller de Grado 2 - 03 Ruta tecnológica, documentación y avances|Apunte]] · [[Humano/Estudio/taller-grado-2/Observaciones/Taller de Grado 2 - 03 Ruta tecnológica, documentación y avances - Observaciones|Observaciones]] · [[Humano/Estudio/taller-grado-2/Practicas/Taller de Grado 2 - 03 Ruta tecnológica, documentación y avances - Práctica|Práctica]]

### Solución P1
- **Requisitos:** historias de usuario («Como docente quiero reservar un laboratorio para…») y requisitos no funcionales (respuesta < 2 s).
- **Diseños:** diagrama de arquitectura (cliente-servidor), modelo entidad-relación, prototipos de pantallas.
- **Construcción:** repositorio con ramas por sprint, integración continua, incrementos por módulo.
- **Pruebas:** casos funcionales por historia, prueba de usabilidad con 5 docentes, prueba de carga.

### Solución P2
«**Planificado:** módulo de reservas y validación de horarios (sprint 2). **Hecho:** reservas con calendario y validación de choques; 18 casos de prueba aprobados (capturas en el anexo). **Pendiente:** notificaciones por correo. **Problemas:** el servidor de pruebas de la facultad no permite correo saliente; se decidió usar un servicio externo en modo de prueba. **Próximos pasos:** notificaciones y capítulo 5.»

### Solución P3
Relacional: los datos son estructurados (docentes, laboratorios, reservas) con relaciones claras; se necesitan transacciones para evitar dobles reservas (consistencia); hay herramientas y conocimiento disponibles en el equipo. NoSQL convendría con datos muy variables o volúmenes enormes, que no es el caso.

### Solución P4
Todos los objetivos con desarrollo y validación (matriz completa); producto desplegado y accesible; documento con la estructura y normas de la carrera; citas y referencias en APA 7; resumen y conclusiones coherentes con los resultados; aprobación escrita del tutor; carta o conformidad de la institución (si aplica); requisitos administrativos del reglamento cumplidos.

## Fuentes originales

- [[Humano/Materias/Taller de Grado 2/Tercera Clase]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
