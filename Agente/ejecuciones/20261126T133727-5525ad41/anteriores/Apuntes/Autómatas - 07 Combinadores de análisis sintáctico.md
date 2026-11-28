---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 07 Combinadores de análisis sintáctico

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 07 Combinadores de análisis sintáctico - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 07 Combinadores de análisis sintáctico - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones|Soluciones]]

## El tipo Parser
Un analizador recibe una lista de símbolos y devuelve **una lista de éxitos**: cada resultado es un valor reconocido y el **resto de la entrada** no consumida.
```haskell
type Parser s a = [s] -> [(a, [s])]
```
- Lista vacía = fallo. Varios elementos = varias formas de analizar (ambigüedad).
- Por ser una lista, el método permite **retroceso** automático.

## Analizadores elementales
```haskell
symbol :: Eq s => s -> Parser s s
symbol a (x:xs) | a == x = [(x, xs)]
symbol _ _               = []

satisfy :: (s -> Bool) -> Parser s s
satisfy p (x:xs) | p x = [(x, xs)]
satisfy _ _            = []

token :: Eq s => [s] -> Parser s [s]          -- reconoce una secuencia
token k xs | k == take (length k) xs = [(k, drop (length k) xs)]
           | otherwise               = []

succeed :: a -> Parser s a                     -- no consume y tiene éxito
succeed v xs = [(v, xs)]

failp :: Parser s a                            -- siempre falla
failp _ = []
```

## Combinadores
Un **combinador** une analizadores pequeños en uno mayor, siguiendo la forma de la gramática:
```haskell
(<|>) :: Parser s a -> Parser s a -> Parser s a          -- alternativa: A → α | β
(p <|> q) xs = p xs ++ q xs

(<*>) :: Parser s (b -> a) -> Parser s b -> Parser s a   -- secuencia: A → α β
(p <*> q) xs = [(f v, zs) | (f, ys) <- p xs, (v, zs) <- q ys]

(<$>) :: (a -> b) -> Parser s a -> Parser s b            -- aplicar función semántica
(f <$> p) xs = [(f v, ys) | (v, ys) <- p xs]
```
Variantes: `<*` y `*>` secuencian pero descartan el resultado de un lado (útil para paréntesis y separadores).

## De la gramática al analizador
La traducción es casi mecánica:

| Gramática | Analizador |
|---|---|
| terminal `a` | `symbol 'a'` |
| `α β` | `... <*> ...` |
| `α | β` | `... <|> ...` |
| ε | `succeed v` |
| no terminal A | función `pA` |

➕ Ejemplo: paréntesis balanceados `S → ( S ) S | ε`, contando el nivel de anidamiento:
```haskell
data Par = Vacio | Anida Par Par

parens :: Parser Char Par
parens =  (\_ x _ y -> Anida x y) <$> symbol '(' <*> parens <*> symbol ')' <*> parens
      <|> succeed Vacio

profundidad :: Par -> Int
profundidad Vacio       = 0
profundidad (Anida x y) = max (1 + profundidad x) (profundidad y)
```

## Advertencias
- Una gramática con **recursión izquierda** hace que el analizador se llame a sí mismo sin consumir entrada: ciclo infinito. Hay que transformarla antes (tema 05).
- El resultado completo es la entrada **totalmente consumida**: se filtran los pares con resto vacío (`[v | (v, []) <- p xs]`).

## ➕ Relación con Functor/Applicative
`<$>` y `<*>` son exactamente `fmap` y `<*>` de la clase `Applicative` cuando `Parser` se define con `newtype`. Bibliotecas reales: **Parsec**, **Megaparsec**, `uu-parsinglib` (de los autores del libro).

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
