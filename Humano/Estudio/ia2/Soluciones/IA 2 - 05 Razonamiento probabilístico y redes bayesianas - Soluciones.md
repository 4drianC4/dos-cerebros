---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: soluciones
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, soluciones, ia2]
---
# Inteligencia Artificial 2 · 05 Razonamiento probabilístico y redes bayesianas · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 05 Razonamiento probabilístico y redes bayesianas|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Práctica|Práctica]]

### Solución P1
`P(+) = 0,99 · 0,01 + 0,05 · 0,99 = 0,0099 + 0,0495 = 0,0594`.
`P(E|+) = 0,0099 / 0,0594 ≈` **0,167 (16,7 %)**. Como la enfermedad es rara, la mayoría de los positivos son falsos positivos.

### Solución P2
`P(D) = 0,5·0,02 + 0,3·0,03 + 0,2·0,05 = 0,010 + 0,009 + 0,010 = 0,029` → **2,9 %**.
`P(M₃|D) = 0,010 / 0,029 ≈` **0,345**.

### Solución P3
`P = P(J|A) · P(M|A) · P(A|¬B,¬E) · P(¬B) · P(¬E) = 0,90 · 0,70 · 0,001 · 0,999 · 0,998 ≈` **0,00063**.

### Solución P4
a) Sí: A es un colisionador no observado. b) No: si suena la alarma, saber que hubo terremoto **reduce** la probabilidad de robo (explicación alternativa). c) Sí: dado A, J y M dependen solo de A (bifurcación).

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
