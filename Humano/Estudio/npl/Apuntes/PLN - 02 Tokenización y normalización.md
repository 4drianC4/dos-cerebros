---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: apunte
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, apunte, npl]
---
# Procesamiento de Lenguaje Natural · 02 Tokenización y normalización

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Observaciones/PLN - 02 Tokenización y normalización - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 02 Tokenización y normalización - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones|Soluciones]]

## Tokenización
Proceso de **dividir un texto en partes pequeñas** (**tokens**) para comprender mejor el lenguaje. Es el primer paso de casi todo procesamiento.

| Tipo | Ejemplo | Ventaja | Desventaja |
|---|---|---|---|
| **Por palabras** | `hola`, `mundo`, `a`, `veces` | tokens con significado | vocabulario enorme; palabras desconocidas |
| **Por caracteres** | `a`, `b`, `c`, `1`, `!`, `=` | vocabulario mínimo, sin desconocidas | secuencias muy largas; poco significado por token |
| **Por subpalabras** | `automóvil` → `auto` + `móvil` | equilibrio; maneja palabras nuevas | tokens menos intuitivos |

➕ Detalles prácticos: signos de puntuación como tokens propios (`¡Hola, mundo!` → `¡`, `Hola`, `,`, `mundo`, `!`), contracciones, números, emojis, URLs.
➕ Las subpalabras se aprenden con algoritmos como **BPE** (*byte pair encoding*: fusionar repetidamente el par de símbolos más frecuente) o **WordPiece**; son las que usan los modelos tipo transformer. Ejemplo: `desordenadamente` → `des` + `orden` + `ada` + `mente`.

## ➕ Normalización
Reducir variantes superficiales para que «Casa», «casa» y «CASA» cuenten igual:
- **Minúsculas.**
- Quitar **signos** y, a veces, **tildes**.
- **Stopwords:** eliminar palabras muy frecuentes y poco informativas (el, la, de, y). Cuidado: en análisis de sentimiento, «no» es importante.
- **Stemming:** recortar a la raíz (`corriendo`, `corrí` → `corr`); rápido pero tosco.
- **Lematización:** llevar a la forma de diccionario (`corrí` → `correr`; `mejores` → `bueno`); más precisa, necesita análisis morfológico.

## ➕ Pipeline típico
```python
import re
texto = "¡Los perros corren rápido! El perro corre."
tokens = re.findall(r"\w+", texto.lower())
stop = {"los", "el"}
tokens = [t for t in tokens if t not in stop]
# ['perros', 'corren', 'rápido', 'perro', 'corre']
```
Con un lematizador (spaCy): `['perro', 'correr', 'rápido', 'perro', 'correr']`.

## ➕ N-gramas
Secuencias de n tokens consecutivos. Bigramas de «me gusta el café»: `me gusta`, `gusta el`, `el café`. Recuperan algo del **orden** que la bolsa de palabras pierde (tema 03).

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
