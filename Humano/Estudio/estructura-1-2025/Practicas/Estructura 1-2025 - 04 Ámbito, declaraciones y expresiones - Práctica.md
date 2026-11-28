---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: practica
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/Apuntes de clases.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, practica, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 04 Ámbito, declaraciones y expresiones · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones|Apunte]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Ámbito
```
var n = 10
procedure mostrar()  print(n)
procedure a()        var n = 20; mostrar()
procedure b()        var n = 30; a()
main: b(); mostrar()
```
¿Qué imprime con ámbito estático y con dinámico?
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Declaraciones
Con `x = 1` exterior, calcula el valor de `let x = 5 and y = x * 2 in x + y` y de la versión secuencial `let x = 5 ; y = x * 2 in x + y`.
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● No determinismo
```c
int k = 1;
int f() { k = k * 3; return k; }
int main() { int r = k + f(); }
```
¿Qué valores puede tomar `r`? ¿Qué propiedad del lenguaje lo permite?
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones#Solución P3|Ver solución]]

### P4 · ● Parámetros
Explica la diferencia entre parámetro formal y actual, y entre paso por valor y por referencia, con un ejemplo de cada uno.
[[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
