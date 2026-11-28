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
# Autómatas y Lenguajes Formales · 08 Repetición, separadores y expresiones con prioridades · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 08 Repetición, separadores y expresiones con prioridades|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Práctica|Práctica]]

### Solución P1
`[("aa", "b"), ("a", "ab"), ("", "aab")]`. Primero la repetición más larga, por cómo se ordenan las alternativas de `many`.

### Solución P2
- `chainl`: `(8 − 3) − 2 = 3` ✔ · `chainr`: `8 − (3 − 2) = 7` ✘.
- Potencia: `chainr` da `2 ^ (3 ^ 2) = 512` ✔ (convención matemática); `chainl` da `(2 ^ 3) ^ 2 = 64`.

### Solución P3
```haskell
natural :: Parser Char Int
natural = foldl (\a d -> 10 * a + digitToInt d) 0 <$> many1 (satisfy isDigit)
lista :: Parser Char [Int]
lista = pack (symbol '[') (listOf natural (symbol ',')) (symbol ']')
```

### Solución P4
```haskell
expr, term, factor :: Parser Char Int
expr   = chainl term   ((+) <$ symbol '+' <|> (-) <$ symbol '-')
term   = chainl factor ((*) <$ symbol '*')
factor = natural <|> pack (symbol '(') expr (symbol ')')
```
`expr "2+3*4"` tiene como primer resultado completo `14`.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
