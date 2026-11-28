---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: observaciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto.md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md"]
tags: [dos-cerebros, ia, observaciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 05 Pruebas de caja negra · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 05 Pruebas de caja negra|Apunte]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 05 Pruebas de caja negra - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 05 Pruebas de caja negra - Soluciones|Soluciones]]

## Ideas clave
- En **caja negra** los casos se diseñan desde la **especificación**, sin mirar el código.
- **Particiones de equivalencia:** dividir las entradas en clases que el sistema debería tratar igual; un caso por clase (válidas e inválidas).
- **Valores límite (BVA):** los defectos se concentran en los bordes; probar el límite y su vecino (2 valores) o el límite y ambos vecinos (3 valores).
- **Tablas de decisión:** combinaciones de condiciones → acciones; útiles cuando hay reglas de negocio. **Grafos causa-efecto:** representan esas relaciones antes de la tabla.
- **Pruebas por intuición (error guessing):** basadas en la experiencia (campos vacíos, caracteres especiales, cero).

## Confusiones y errores frecuentes
- Probar solo clases válidas.
- Combinar varias clases inválidas en el mismo caso: si falla, no se sabe cuál lo causó.
- Elegir los límites mal cuando el intervalo es abierto (`> 18` frente a `≥ 18`).

## Lo que el original deja flojo
La clase presenta particiones e intuición; los valores límite y las tablas de decisión los añadió el apunte. Practica las tres técnicas sobre el mismo requisito.

## Conexiones
- Tema 04: caja blanca es complementaria.
- Tema 02: como la prueba exhaustiva es imposible, se eligen representantes.

## Autoevaluación rápida
1. ¿Por qué se prueba un solo representante por clase?
2. Para `1 ≤ n ≤ 100`, ¿qué valores límite (2 valores) pruebas?
3. ¿Cuántas reglas tiene una tabla de decisión completa con 3 condiciones booleanas?

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
