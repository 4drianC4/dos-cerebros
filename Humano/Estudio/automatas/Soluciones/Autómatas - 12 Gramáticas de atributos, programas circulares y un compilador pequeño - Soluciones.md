---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 12 Gramáticas de atributos, programas circulares y un compilador pequeño · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Práctica|Práctica]]

### Solución P1
a) sintetizado · b) heredado · c) heredado · d) sintetizado.

### Solución P2
Sintetizado (mínimo): hojas 5, 2, 7 → nodo interno `min(2, 7) = 2` → raíz `min(5, 2) = 2`.
Heredado (valor a colocar): la raíz pasa 2 a todos los hijos.
Resultado: `Nodo (Hoja 2) (Nodo (Hoja 2) (Hoja 2))`.

### Solución P3
```haskell
repMin :: Arbol -> Arbol
repMin t = t'
  where (m, t') = aux t m
        aux (Hoja i)   r = (i, Hoja r)
        aux (Nodo l d) r = (min ml md, Nodo l' d')
          where (ml, l') = aux l r
                (md, d') = aux d r
```
`m` se usa antes de calcularse; funciona porque el primer componente no depende de `r`.

### Solución P4
Código: `Push 8, Push 3, Sub, Push 2, Mul`.
Ejecución (tope a la izquierda): `[8]` → `[3, 8]` → `Sub` toma `b = 3` (tope) y `a = 8` y calcula `a − b = 5` → `[5]` → `[2, 5]` → `Mul` → `[10]`.
Si se calculara `tope − segundo`, se obtendría `−5`: ese es el error del listado.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
