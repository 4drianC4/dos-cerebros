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
# Autómatas y Lenguajes Formales · 08 Repetición, separadores y expresiones con prioridades

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Soluciones|Soluciones]]

## Repetición y opción
```haskell
many  :: Parser s a -> Parser s [a]            -- P*
many p  = (:) <$> p <*> many p <|> succeed []

many1 :: Parser s a -> Parser s [a]            -- P+
many1 p = (:) <$> p <*> many p

option :: Parser s a -> a -> Parser s a        -- P?
option p d = p <|> succeed d
```
➕ `many` devuelve todas las longitudes posibles (de mayor a menor). Una versión **determinista** (`greedy`) se queda con la más larga, más eficiente.

## Números naturales
```haskell
digit   = (\c -> ord c - ord '0') <$> satisfy isDigit
natural = foldl (\a b -> a * 10 + b) 0 <$> many1 digit
-- natural "123+x" ==> [(123, "+x"), ...]
```

## Delimitadores y separadores
```haskell
pack :: Parser s a -> Parser s b -> Parser s c -> Parser s b
pack open p close = open *> p <* close         -- ( p )

listOf :: Parser s a -> Parser s b -> Parser s [a]
listOf p sep = (:) <$> p <*> many (sep *> p)   -- p (sep p)*

parenthesized p = pack (symbol '(') p (symbol ')')
commaList     p = listOf p (symbol ',')
```

## Cadenas de operadores: chainl y chainr
Para `E → E op T | T` (asociativo a la izquierda) no se puede usar recursión izquierda; se reconoce `T (op T)*` y se **combina de izquierda a derecha**:
```haskell
chainl :: Parser s a -> Parser s (a -> a -> a) -> Parser s a
chainl p op = foldl (\x (f, y) -> f x y) <$> p <*> many ((,) <$> op <*> p)

chainr :: Parser s a -> Parser s (a -> a -> a) -> Parser s a   -- asociativo a la derecha
```
`8 - 3 - 2` con `chainl` da `(8 − 3) − 2 = 3`; con `chainr` daría `8 − (3 − 2) = 7`.

## Expresiones aritméticas con prioridades
```haskell
expr   = chainl term   (Suma <$ symbol '+' <|> Resta <$ symbol '-')
term   = chainl factor (Mul  <$ symbol '*')
factor = Num <$> natural <|> parenthesized expr
```
Cada nivel de prioridad es un nivel de `chainl`; el factor más fuerte (números y paréntesis) está al fondo.

## Expresiones generalizadas
Con muchos niveles de prioridad, se define **una vez** el esquema y se aplica con una lista de operadores por nivel:
```haskell
gen ops p = chainl p (choice ops)
expr = foldr gen factor [ [suma, resta], [mul, divi], [potencia] ]
```
Añadir un operador nuevo es agregarlo a la lista correspondiente.

## ➕ Ejemplo de evaluación
`2 + 3 * (4 - 1)`: `term` reconoce `3 * (4 − 1) = 9`; `expr` suma `2 + 9 = 11`.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
