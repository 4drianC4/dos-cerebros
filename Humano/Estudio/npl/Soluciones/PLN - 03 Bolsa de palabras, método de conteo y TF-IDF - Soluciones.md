---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: soluciones
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, soluciones, npl]
---
# Procesamiento de Lenguaje Natural · 03 Bolsa de palabras, método de conteo y TF-IDF · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Práctica|Práctica]]

### Solución P1
Vocabulario: `[el, gato, come, perro, duerme]`.

| | el | gato | come | perro | duerme |
|---|---|---|---|---|---|
| d1 | 1 | 1 | 1 | 0 | 0 |
| d2 | 1 | 0 | 1 | 1 | 0 |
| d3 | 1 | 1 | 0 | 0 | 1 |

### Solución P2
`df`: el 3, gato 2, come 2, perro 1, duerme 1 → IDF: el `log 1 = 0`; gato y come `log 1,5 ≈ 0,176`; perro y duerme `log 3 ≈ 0,477`.
- d1: **`(0; 0,176; 0,176; 0; 0)`**
- d2: **`(0; 0; 0,176; 0,477; 0)`**
«el» desaparece por estar en todos.

### Solución P3
«el perro mordió al hombre» y «el hombre mordió al perro»; también «no es bueno, es malo» y «no es malo, es bueno».

### Solución P4
Consulta `(0; 0,176; 0,176; 0; 0)` = d1 → coseno **1** con d1. Con d2 comparte solo «come»: `0,176² / (0,249 · 0,508) ≈ 0,25`. Con d3 comparte solo «gato»: también ≈ 0,25. Gana **d1**.

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
