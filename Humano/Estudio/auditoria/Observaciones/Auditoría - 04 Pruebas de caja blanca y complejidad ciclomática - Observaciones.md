---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: observaciones
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md"]
tags: [dos-cerebros, ia, observaciones, auditoria]
---
# Evaluación y Auditoría de Sistemas · 04 Pruebas de caja blanca y complejidad ciclomática · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Apuntes/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática|Apunte]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones|Soluciones]]

## Ideas clave
- En **caja blanca** los casos se diseñan **mirando el código**. Criterios de cobertura, de menos a más exigente: sentencias, decisiones (ramas), condiciones, decisión/condición, caminos.
- **Complejidad ciclomática de McCabe** `V(G)`: número de caminos independientes del grafo de flujo = número mínimo de casos para cubrir caminos básicos.
- Tres fórmulas que deben coincidir: `V(G) = A − N + 2`, `V(G) = P + 1` (P = nodos de decisión simples), `V(G) = número de regiones` (contando la exterior).
- Interpretación: 1–10 simple; 11–20 moderado; 21–50 complejo; > 50 no comprobable.

## Confusiones y errores frecuentes
- Contar una condición compuesta (`a > 0 && b > 0`) como una sola decisión: para McCabe cuenta como **dos**.
- Olvidar la región exterior (o contarla dos veces).
- Creer que la cobertura del 100 % de sentencias garantiza la cobertura de decisiones.

## Lo que el original deja flojo
Corrección ya señalada en el apunte: la fórmula `V(G) = #Reg + 1` del original solo vale si no se cuenta la región exterior.

## Conexiones
- Tema 05: caja negra complementa a la blanca.
- Algoritmos, tema 01: el grafo de flujo refleja la estructura que se verifica con Hoare.

## Autoevaluación rápida
1. ¿Qué mide `V(G)`?
2. ¿Cuántos casos exige la cobertura de decisiones para un `if` sin `else`?
3. ¿Cuánto vale `V(G)` para un programa sin decisiones?

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
