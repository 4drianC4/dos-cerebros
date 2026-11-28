---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: soluciones
ejecucion: 20261126T095622-4400e6d2
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, soluciones, npl]
---
# Procesamiento de Lenguaje Natural: soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Observaciones/PLN - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - Práctica|Práctica]] · [[Humano/Estudio/npl/Simulacros/PLN - Simulacro|Simulacro]]

### Solución P1
Los modelos operan con números; el vector traduce el texto a una representación numérica que pueden procesar (fuente: [[Humano/Materias/NPL/Teoría#Vectores]]).

### Solución P2
Palabras: `¡`, `Hola`, `,`, `mundo`, `!` (o `Hola`, `mundo` si se quitan signos). Caracteres: `¡ H o l a , ␣ m u n d o !`.

### Solución P3
`desordenado` → `des` + `orden` + `ado`; `programación` → `program` + `ación`.

### Solución P4
Vocabulario: `[café, el, gusta, me, mucho]`. D1 = (1,1,1,1,0); D2 = (1,1,1,1,1).

### Solución P5
Se ignora el orden: «me gusta el café» y «el café me gusta» tendrían el mismo vector; solo «mucho» los diferencia.

### Solución P6
`a·b = 1`; `‖a‖ = ‖b‖ = √2`; `cos = 1/2 = 0,5`.

### Solución S1
Representación numérica (magnitud y dirección / matriz de escalares). Usos: separar o clasificar textos, agrupar documentos.

### Solución S2
Palabras: interpretables, vocabulario grande. Caracteres: vocabulario mínimo, secuencias largas. Subpalabras: compromiso, manejan palabras nuevas.

### Solución S3
Vocabulario `[el, la, luna, sale, sol]`: D1 = (1,0,0,1,1), D2 = (1,0,0,1,1), D3 = (0,1,1,1,0). D1 y D2 coinciden porque la bolsa de palabras no considera el orden.

### Solución S4
Aparece en casi todos los documentos, así que no discrimina. TF-IDF le asigna peso bajo; también se puede eliminar como *stopword* (Propuesta de IA pendiente de contrastar).

**Rúbrica:** concepto correcto 50 %, procedimiento 30 %, justificación 20 %.

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
