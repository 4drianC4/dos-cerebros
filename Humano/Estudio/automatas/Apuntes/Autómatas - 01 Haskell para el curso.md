---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 01 Haskell para el curso

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 01 Haskell para el curso - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 01 Haskell para el curso - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones|Soluciones]]

El curso implementa gramáticas y analizadores en **Haskell**. Este apunte reúne lo mínimo del lenguaje que se usa en el resto.

## Tipos y funciones
```haskell
doble :: Int -> Int
doble x = 2 * x

suma :: Int -> Int -> Int        -- currificada: suma 3 es una función
suma x y = x + y
```
- Las funciones son **puras** y de **primera clase**: se pasan y devuelven como valores.
- **Aplicación parcial:** `suma 3 :: Int -> Int`.
- **Listas:** `[1,2,3] = 1 : 2 : 3 : []`; `String = [Char]`.
- **Tuplas:** `(1, "a") :: (Int, String)`.

## `data` frente a `type` (de clase)
- `data` crea un **tipo nuevo** con constructores propios:
```haskell
data Arbol = Hoja Int | Nodo Arbol Arbol
data Expr  = Num Int | Suma Expr Expr | Mul Expr Expr
```
- `type` solo da un **nombre alternativo** a un tipo existente:
```haskell
type Nombre = String
type Parser s a = [s] -> [(a, [s])]
```
➕ También existe `newtype` (un constructor con un campo; tipo nuevo sin costo en ejecución).

## Polimorfismo y generalización
Una función puede ser **polimórfica**: funciona para cualquier tipo. La clase lo menciona como «generalizar las salidas para que sirvan con cualquier data type».
```haskell
longitud :: [a] -> Int
longitud []     = 0
longitud (_:xs) = 1 + longitud xs
```

## Coincidencia de patrones y recursión
```haskell
evalua :: Expr -> Int
evalua (Num n)    = n
evalua (Suma a b) = evalua a + evalua b
evalua (Mul a b)  = evalua a * evalua b
```

## ➕ Funciones de orden superior que aparecen siempre

| Función | Tipo | Ejemplo |
|---|---|---|
| `map` | `(a -> b) -> [a] -> [b]` | `map doble [1,2] = [2,4]` |
| `filter` | `(a -> Bool) -> [a] -> [a]` | `filter even [1..6] = [2,4,6]` |
| `foldr` | `(a -> b -> b) -> b -> [a] -> b` | `foldr (+) 0 [1,2,3] = 6` |
| `.` | composición | `(doble . (+1)) 3 = 8` |

## ➕ Clases de tipos
`Eq` (==), `Ord` (<), `Show` (convertir a texto), `Functor` (`fmap`), `Applicative` (`<*>`), `Monad` (`>>=`). Los analizadores del tema 07 son una instancia natural de estas clases.

## ➕ Evaluación perezosa
Haskell evalúa solo lo que necesita. Permite listas infinitas (`[1..]`) y los **programas circulares** del tema 12.

## Fuentes originales

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
