---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 07 Combinadores de análisis sintáctico · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 07 Combinadores de análisis sintáctico|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 07 Combinadores de análisis sintáctico - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 07 Combinadores de análisis sintáctico - Práctica|Práctica]]

### Solución P1
`s` es el tipo de los símbolos de entrada, `a` el del resultado. La función recibe la lista de símbolos y devuelve pares (resultado, resto). Es una lista porque puede haber **cero** (fracaso), **uno** o **varios** análisis posibles (gramáticas ambiguas o alternativas que consumen distinto).

### Solución P2
a) `[('a', "bc")]` · b) `[]` · c) `[(1, "xy")]` · d) `[('b', "z")]`.

### Solución P3
`symbol 'a'` da `('a', "bc")`; sobre `"bc"`, `symbol 'b'` da `('b', "c")`. Resultado: `[("ab", "c")]`.

### Solución P4
```haskell
parens :: Parser Char Int
parens = (\_ p _ q -> max (1 + p) q) <$> symbol '(' <*> parens <*> symbol ')' <*> parens
     <|> succeed 0
```

### Solución P5
```haskell
parseCompleto p xs = [ r | (r, resto) <- p xs, null resto ]
```

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
