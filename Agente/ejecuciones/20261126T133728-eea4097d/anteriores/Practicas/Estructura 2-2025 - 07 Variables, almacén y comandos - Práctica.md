---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 07 Variables, almacén y comandos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 07 Variables, almacén y comandos|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Tiempo de vida
Clasifica cada variable (estática, de pila, de montículo explícita o implícita):
```c
int total;                       // (a)
void f() { static int k; int i;  // (b) k, (c) i
           int *p = malloc(4); } // (d) *p
```
y (e) un objeto creado con `new` en Java.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Referencias colgantes
```c
int *g() { int x = 5; return &x; }
int main() { int *p = g(); printf("%d", *p); }
```
¿Qué problema hay? Da otro ejemplo con `free`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● l-valor y r-valor
En `a[i] = a[i + 1] + x;`, indica qué se usa como l-valor y qué como r-valor.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Basura
```c
int *p = malloc(sizeof(int));
p = malloc(sizeof(int));
```
¿Qué ocurre con la primera celda? ¿Qué haría un lenguaje con recolector?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
