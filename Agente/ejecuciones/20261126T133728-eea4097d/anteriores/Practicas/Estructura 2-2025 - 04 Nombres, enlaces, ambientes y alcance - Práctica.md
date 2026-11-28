---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw.md"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 04 Nombres, enlaces, ambientes y alcance · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Conceptos
Define enlace, ambiente, bloque y alcance.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Estático y dinámico
```c
int x = 1;
void g()     { print(x); }
void f()     { int x = 2; g(); }
void h()     { int x = 3; f(); }
int main()   { g(); f(); h(); }
```
¿Qué imprime con alcance estático? ¿Y con dinámico?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Ocurrencias
En `let x = 5 in let y = x + 1 in x * y`, marca las ocurrencias de enlace y las aplicadas, y calcula el valor.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Tiempo de vida y alcance
Explica el tiempo de vida y el alcance de: (a) una variable local automática; (b) una `static` local; (c) una global; (d) un objeto creado con `malloc`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
