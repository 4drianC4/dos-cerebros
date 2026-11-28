---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 07 Variables, almacén y comandos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 07 Variables, almacén y comandos|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 07 Variables, almacén y comandos - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones|Soluciones]]

## Ideas clave
- Una **variable** es una entidad que contiene un valor que puede cambiar. Modelo abstracto: el **almacén** es una colección de celdas con estado (asignada/no asignada) y contenido.
- Por **tiempo de vida**: estáticas (todo el programa), de pila (una activación), de montículo explícitas (`new`/`malloc` hasta `delete`/`free`) y de montículo implícitas (recolector de basura).
- **Referencia colgante:** puntero a una celda ya liberada. **Basura:** celda asignada que ya no es accesible.
- **Comandos:** asignación, llamada a procedimiento, secuencia, colateral, condicional, iterativo (definido e indefinido).

## Confusiones y errores frecuentes
- Devolver un puntero a una variable local de una función (queda colgante al terminar la activación).
- Confundir el **l-valor** (la ubicación, lado izquierdo de `=`) con el **r-valor** (el contenido).
- Pensar que un recolector de basura evita todas las fugas: los objetos alcanzables pero inútiles siguen ocupando memoria.

## Lo que el original deja flojo
Los apuntes de clase clasifican variables y comandos sin código; la práctica pide reconocer cada caso en programas.

## Conexiones
- Tema 04: tiempo de vida frente a alcance.
- Tema 08: el paso por referencia comparte celdas del almacén.

## Autoevaluación rápida
1. ¿Qué es una referencia colgante?
2. ¿Qué diferencia hay entre l-valor y r-valor?
3. Da un ejemplo de comando iterativo definido e indefinido.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
