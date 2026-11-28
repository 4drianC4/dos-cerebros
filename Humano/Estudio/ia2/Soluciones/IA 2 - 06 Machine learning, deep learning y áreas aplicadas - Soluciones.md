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
# Inteligencia Artificial 2 · 06 Machine learning, deep learning y áreas aplicadas · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 06 Machine learning, deep learning y áreas aplicadas|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Práctica|Práctica]]

### Solución P1
Exactitud `(40 + 30) / 100 = 0,70`. Precisión `40 / 50 = 0,80`. Recall `40 / 60 ≈ 0,667`. F1 `2 · 0,8 · 0,667 / (0,8 + 0,667) ≈ 0,727`.

### Solución P2
Exactitud `9 950 / 10 000 = 99,5 %`; recall `0 / 50 = 0`. La exactitud engaña con clases desbalanceadas; hay que mirar recall, precisión, F1 o el área bajo la curva.

### Solución P3
**Sobreajuste.** Más datos o aumento de datos, regularización (L2, dropout), un modelo más simple, parada temprana y validación cruzada.

### Solución P4
a) **CNN** (o un modelo preentrenado ajustado). Riesgo: sesgo si los datos vienen de un solo hospital o población; el diagnóstico final debe ser médico.
b) **Transformer** (por ejemplo, un modelo tipo BERT ajustado) o TF-IDF con un clasificador lineal. Riesgo: privacidad de los datos de los clientes y errores con lenguaje regional no representado.

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
