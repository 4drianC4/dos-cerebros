---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw.md"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 06 Expresiones · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 06 Expresiones|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 06 Expresiones - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 06 Expresiones - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Precedencia y asociatividad
Evalúa con las reglas usuales de C: (a) `2 + 3 * 4 - 1`; (b) `20 / 4 / 5`; (c) `1 < 2 == 1`; (d) en Python, `2 ** 3 ** 2`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 06 Expresiones - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Cortocircuito
```c
int i = 0;
if (i != 0 && 10 / i > 1) printf("A");
if (i == 0 || f()) printf("B");
```
¿Qué se imprime? ¿Se llama a `f`? ¿Qué pasaría con `&` en lugar de `&&`?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 06 Expresiones - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● Orden de los operandos
```c
int a = 1;
int f() { a = a + 10; return 3; }
int main() { int r = a + f(); }
```
¿Qué valores puede tener `r`? ¿Por qué?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 06 Expresiones - Soluciones#Solución P3|Ver solución]]

### P4 · ● Tipos de expresión
Da un ejemplo de expresión literal, agregado, condicional y llamada a función en el lenguaje que prefieras.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 06 Expresiones - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
