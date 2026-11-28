---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 11 Composicionalidad - folds, álgebras y semántica

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones|Soluciones]]

## Idea
Una función es **composicional** si el significado de una estructura se calcula a partir del significado de sus partes. Toda función composicional sobre un tipo de datos se puede escribir con un **fold** sobre ese tipo.

## Fold sobre listas
```haskell
foldr :: (a -> b -> b) -> b -> [a] -> b
foldr f e []     = e
foldr f e (x:xs) = f x (foldr f e xs)
-- sum = foldr (+) 0 ; length = foldr (\_ n -> n + 1) 0
```
El fold reemplaza cada constructor (`:` y `[]`) por una función (`f` y `e`).

## Álgebras y folds para cualquier tipo
Para `data Arbol = Hoja Int | Nodo Arbol Arbol`, el **tipo álgebra** agrupa una función por constructor:
```haskell
type ArbolAlg r = (Int -> r, r -> r -> r)

foldArbol :: ArbolAlg r -> Arbol -> r
foldArbol (hoja, nodo) = f where
   f (Hoja n)   = hoja n
   f (Nodo l r) = nodo (f l) (f r)

suma   = foldArbol (id, (+))
altura = foldArbol (const 0, \l r -> 1 + max l r)
hojas  = foldArbol (const 1, (+))
```

## Semántica algebraica de expresiones
```haskell
data Expr = Num Int | Suma Expr Expr | Mul Expr Expr | Var String | Let String Expr Expr

evalAlg :: ExprAlg (Env -> Int)      -- el significado es una función del ambiente
```
- **Evaluación con ambiente:** para variables y definiciones (`let x = 2 in x * x`), el resultado es una función `Env -> Int`, donde `Env` asocia nombres a valores.
- Cambiando el álgebra se obtienen otros significados sin tocar el recorrido: imprimir, contar operaciones, compilar a instrucciones de pila.

## Lenguajes estructurados en bloques
En un lenguaje con bloques anidados, cada uso de variable debe referirse a la declaración visible más cercana. Un fold puede calcular, para cada uso, su **nivel de anidamiento** y su **desplazamiento**, o detectar variables no declaradas o declaradas dos veces. Para ello el álgebra lleva un parámetro heredado (el ambiente de declaraciones de los bloques que rodean) y devuelve un resultado sintetizado (errores, código).

## Integrar la semántica en el analizador
1. **Insertar funciones semánticas** directamente en el parser (en vez de construir el AST, calcular el valor).
2. **Aplicar un fold** al AST después de analizar.
3. **Deforestación:** fusionar ambos pasos para no construir el árbol intermedio.
4. **Usar una clase** en lugar de sintaxis abstracta, o **pasar el álgebra al analizador**: el mismo parser sirve para cualquier semántica.

## ➕ Ejemplo de compilación a máquina de pila
```haskell
compAlg = (\n -> [Push n], \a b -> a ++ b ++ [Add], \a b -> a ++ b ++ [Mul])
-- (2 + 3) * 4  ==>  [Push 2, Push 3, Add, Push 4, Mul]
```

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
