---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf", "Humano/Materias/EstructuraYSemantica22025/cap1/TiposDeClasificacion.canvas", "Humano/Materias/EstructuraYSemantica22025/cap6/paradigmasLP.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/LenguajesDeProgramacion.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 01 Lenguajes, traductores y paradigmas · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas - Práctica|Práctica]]

### Solución P1

| | Compilador | Intérprete | Híbrido |
|---|---|---|---|
| Traducción | Una vez, antes de ejecutar | Continua, durante la ejecución | Compila a bytecode una vez |
| Ejecución | Rápida | Lenta | Intermedia (con JIT, cercana a compilado) |
| Errores | Muchos se detectan antes de ejecutar | Al llegar a la línea | Sintácticos y de tipos al compilar |

### Solución P2
C imperativo · Haskell funcional · Prolog lógico · Java orientado a objetos · SQL declarativo de consulta · Scheme funcional · Python multiparadigma (imperativo, OO, con rasgos funcionales).

### Solución P3
```c
int s = 0;
for (int i = 0; i < n; i++) s = s + a[i];   // estado mutable
```
```haskell
suma []     = 0
suma (x:xs) = x + suma xs                   -- sin asignaciones
```
En el imperativo, el resultado se va construyendo modificando `s`; en el funcional se define qué es la suma, por casos, sin estado.

### Solución P4
a) La sobrecarga permite escribir `a + b` para tipos propios (más legible), pero si se abusa oculta qué hace el operador (menos fiable).
b) El `goto` rompe la estructura: el flujo es difícil de seguir (peor legibilidad) y propenso a errores. Es el centro de la crítica de Dijkstra.
c) La verificación estática detecta errores de tipo antes de ejecutar (más fiable) y documenta las intenciones (más legible), a costa de escribir más.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/TiposDeClasificacion.canvas]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/paradigmasLP.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/LenguajesDeProgramacion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
