---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 05 Declaraciones y bloques · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 05 Declaraciones y bloques|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 05 Declaraciones y bloques - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones|Soluciones]]

## Ideas clave
- Una **declaración** produce enlaces (y puede crear entidades). Tipos simples: de tipo, de constante, de variable, de procedimiento o función.
- Composición:
  - **Colateral** `D1 and D2`: ambas se elaboran en el **mismo ambiente**; `D2` no ve lo que declara `D1`.
  - **Secuencial** `D1 ; D2`: `D2` se elabora en el ambiente ya ampliado por `D1`.
  - **Recursiva:** la declaración ve sus propios enlaces (necesario para funciones recursivas y mutuamente recursivas).
- Bloques según su contenido: de comandos, de expresiones (`let … in …`), de declaraciones.

## Confusiones y errores frecuentes
- Evaluar una declaración colateral como si fuera secuencial.
- Creer que toda declaración de función es automáticamente recursiva (en ML hace falta `fun` o `val rec`; en Scheme, `letrec`).
- Confundir declaración (crea el enlace) con definición (además reserva memoria o da el cuerpo), distinción que importa en C.

## Lo que el original deja flojo
El material enumera las formas de composición con poca ejemplificación; el apunte añadió un ejemplo de ambiente.

## Conexiones
- Tema 04: los enlaces que producen las declaraciones forman el ambiente.
- Tema 10: `let`, `let*` y `letrec` de Scheme son colateral, secuencial y recursiva.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre `D1 and D2` y `D1 ; D2`?
2. ¿Por qué una función recursiva necesita una declaración recursiva?
3. ¿Qué es un bloque de expresión?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
