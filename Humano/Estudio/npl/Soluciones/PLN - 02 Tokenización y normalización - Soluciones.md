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
# Procesamiento de Lenguaje Natural · 02 Tokenización y normalización · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 02 Tokenización y normalización|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 02 Tokenización y normalización - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 02 Tokenización y normalización - Práctica|Práctica]]

### Solución P1
Tokens tras minúsculas y quitar signos: `los estudiantes de la umsa llegaron a la biblioteca y estudiaron en grupo`.
Sin stopwords: **`[estudiantes, umsa, llegaron, biblioteca, estudiaron, grupo]`**.

### Solución P2

| Palabra | Stemming (aprox.) | Lematización |
|---|---|---|
| corriendo | corr | correr |
| corrieron | corr | correr |
| mejores | mejor | mejor (o bueno) |
| estudiantes | estudi | estudiante |
| fue | fue | ser / ir (ambiguo) |

### Solución P3
Bigramas (4): el gato · gato no · no come · come pescado.
Trigramas (3): el gato no · gato no come · no come pescado.
En general, `5 − n + 1`.

### Solución P4
a) Quitar stopwords (no aportan al tema), lematizar (agrupa variantes); los bigramas ayudan poco.
b) **No** quitar negaciones («no», «nunca»); usar bigramas para capturar «no bueno»; lematizar es opcional.

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
