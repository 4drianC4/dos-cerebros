---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ihc
tipo: apunte
ejecucion: 20261126T134832-bc30aba2
fuentes: ["Humano/Materias/Interacción Humano Computador/Factores humanos la memoria.md"]
tags: [dos-cerebros, ia, apunte, ihc]
---
# Interacción Humano Computador · 03 Memoria, carga cognitiva y heurísticas de usabilidad

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ihc/IHC - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ihc/Observaciones/IHC - 03 Memoria, carga cognitiva y heurísticas de usabilidad - Observaciones|Observaciones]] · [[Humano/Estudio/ihc/Practicas/IHC - 03 Memoria, carga cognitiva y heurísticas de usabilidad - Práctica|Práctica]] · [[Humano/Estudio/ihc/Soluciones/IHC - 03 Memoria, carga cognitiva y heurísticas de usabilidad - Soluciones|Soluciones]]

## Usabilidad
La **usabilidad** es la facilidad con la que las personas manejan una herramienta. En la web es además un factor importante para el **posicionamiento** (los buscadores premian sitios usables y rápidos).

## La memoria humana ➕

| Memoria | Capacidad | Duración | Implicación |
|---|---|---|---|
| Sensorial | grande | milisegundos | lo que no se atiende se pierde |
| **De corto plazo (de trabajo)** | limitada (≈ 7 ± 2 elementos; hoy se estima ≈ 4 grupos) | segundos | no pedir recordar datos de una pantalla a otra |
| De largo plazo | prácticamente ilimitada | años | aprovechar convenciones aprendidas |

La memoria de corto plazo está muy ligada al aprendizaje: retiene la información un instante para procesarla. Técnica útil: **agrupar** (*chunking*): un teléfono 70712345 se recuerda mejor como 707-123-45.

## Reconocer en lugar de recordar
Es una de las **10 heurísticas** de usabilidad. No obligar al usuario a memorizar ni a perder tiempo recordando información que el sistema puede mostrarle:
- **Reconocer** es más fácil que recordar: la interfaz da **pistas** que facilitan recuperar la información.
- **Reduce la carga cognitiva** y permite concentrarse en la tarea.
Ejemplos: menús visibles en vez de comandos escritos, autocompletado, historial de búsquedas recientes, íconos con etiqueta, mostrar el formato esperado («dd/mm/aaaa»).

## Carga cognitiva
Cuantas más cosas hay que procesar, **más errores**: es mejor que **el sistema recuerde antes que el usuario**.
➕ Cómo reducirla:
- Mostrar solo lo necesario en cada paso (**divulgación progresiva**).
- Agrupar y ordenar la información (proximidad, tema 04).
- Valores por defecto razonables; recordar datos ya ingresados.
- Lenguaje claro; evitar jerga.
- Consistencia: lo mismo siempre se ve y funciona igual.

## ➕ Las 10 heurísticas de Nielsen
1. **Visibilidad del estado del sistema** (barra de progreso, «guardando…»).
2. **Correspondencia con el mundo real** (lenguaje y conceptos del usuario; ícono de papelera).
3. **Control y libertad del usuario** (deshacer, cancelar, salida clara).
4. **Consistencia y estándares** (mismas palabras y acciones en todo el sistema y como en otras apps).
5. **Prevención de errores** (deshabilitar el botón hasta completar los campos; confirmar borrados).
6. **Reconocer antes que recordar.**
7. **Flexibilidad y eficiencia de uso** (atajos de teclado para expertos).
8. **Diseño estético y minimalista** (sin información irrelevante).
9. **Ayudar a reconocer, diagnosticar y recuperarse de errores** (mensajes en lenguaje claro con la solución: «la contraseña debe tener 8 caracteres», no «Error 0x45»).
10. **Ayuda y documentación** (fácil de buscar, centrada en tareas).

## ➕ Evaluación heurística
3 a 5 evaluadores revisan la interfaz contra las 10 heurísticas de forma independiente, anotan cada problema con su **severidad** (0 = no es problema … 4 = catastrófico) y luego consolidan. Es barata y rápida, y complementa (no reemplaza) las pruebas con usuarios.

## Fuentes originales

- [[Humano/Materias/Interacción Humano Computador/Factores humanos la memoria]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
