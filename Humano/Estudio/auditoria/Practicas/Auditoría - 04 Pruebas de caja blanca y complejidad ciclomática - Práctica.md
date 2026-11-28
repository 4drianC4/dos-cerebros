---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: practica
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md"]
tags: [dos-cerebros, ia, practica, auditoria]
---
# Evaluación y Auditoría de Sistemas · 04 Pruebas de caja blanca y complejidad ciclomática · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática|Apunte]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Coberturas
Para `if (a > 0 && b > 0) x = 1;`, da el mínimo de casos para cobertura de sentencias, de decisiones y de condiciones.
[[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Complejidad ciclomática
```
1  leer a, b
2  si a > b entonces
3     mientras a > 0 hacer
4        a = a - b
5     fin mientras
6  sino
7     si b == 0 entonces imprimir "cero"
8  fin si
9  imprimir a
```
Dibuja el grafo de flujo y calcula `V(G)` con las tres fórmulas.
[[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Caminos básicos
Para el programa de P2, escribe un conjunto de caminos básicos y un caso de prueba (valores de entrada) para cada uno.
[[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● ¿Encuentras el defecto?
Analizando el código de P2, encuentra una entrada para la que el programa no termina. ¿Qué criterio de cobertura la habría revelado y cuál no?
[[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones#Solución P4|Ver solución]]

### P5 · ●● Condiciones compuestas
Calcula `V(G)` de `si (x > 0 y y > 0) o z == 1 entonces A sino B` contando las condiciones simples.
[[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
