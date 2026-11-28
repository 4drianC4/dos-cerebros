---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 04 Nombres, enlaces, ambientes y alcance · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones|Soluciones]]

## Ideas clave
- Un **enlace** (binding) asocia un identificador con una entidad (valor, variable, función, tipo). Un **ambiente** es el conjunto de enlaces vigentes en un punto del programa.
- Ocurrencias de un identificador: **de enlace** (donde se declara) y **aplicada** (donde se usa).
- **Bloque:** construcción que delimita declaraciones. **Alcance:** región del programa donde un enlace es visible.
- **Alcance estático (léxico):** un identificador libre se resuelve en el bloque que lo **contiene textualmente**. **Alcance dinámico:** se resuelve con la declaración más reciente en la **pila de llamadas**.
- **Tiempo de vida** (cuándo existe la entidad) no es lo mismo que **alcance** (dónde es visible su nombre).

## Confusiones y errores frecuentes
- Resolver con alcance dinámico buscando en el bloque que llama **textualmente**: debe ser la cadena de llamadas en ejecución.
- Pensar que una variable `static` local de C tiene alcance global: vive todo el programa, pero solo es visible en su función.
- Olvidar que una declaración interna **oculta** a la externa del mismo nombre.

## Lo que el original deja flojo
El ejercicio de examen está resuelto, pero el material no compara varias cadenas de llamadas. La práctica lo hace.

## Conexiones
- Tema 05: las declaraciones crean los enlaces.
- Tema 07: el tiempo de vida depende de cómo se asigna el almacenamiento.
- Tema 11: variables libres y ligadas en el cálculo λ siguen alcance estático.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre alcance estático y dinámico?
2. ¿Qué es una ocurrencia de enlace?
3. Da un ejemplo de variable con tiempo de vida largo y alcance pequeño.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
