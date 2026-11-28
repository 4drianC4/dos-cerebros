---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap6/Programación imperativa - Programación funcional.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ML.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 10 Programación funcional

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 10 Programación funcional - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 10 Programación funcional - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 10 Programación funcional - Soluciones|Soluciones]]

## Idea
Un programa es una **función**: recibe parámetros y produce un resultado. Rasgos:
1. El elemento clave son las **funciones parametrizadas** (`función parámetros = expresión`).
2. **No hay variables ni asignaciones**: los parámetros ocupan su lugar.
3. **No hay ciclos**: se usa **recursión**.
4. **Transparencia referencial:** el valor de una función depende solo de sus parámetros, no de la historia de ejecución.
5. Las funciones son **valores de primera clase**: se pasan como argumentos y se devuelven.

Conceptos clave: expresiones, funciones, **polimorfismo paramétrico** (`id x = x` sirve para cualquier tipo), abstracción de datos y **evaluación perezosa**.

| Ventajas | Desventajas |
|---|---|
| Fácil de probar y razonar | Curva de aprendizaje alta |
| Evita errores de mutabilidad | Menos bibliotecas en algunos casos |
| Se adapta a concurrencia y paralelismo | Puede ser difícil de depurar |
| Favorece la composición | Menor adopción industrial; a veces menos eficiente |

## Imperativo frente a funcional
```c
int suma = 0;                         // imperativo: estado que cambia
for (int i = 1; i <= n; i++) suma += i*i*i;
```
```haskell
sumaCubos n = sum [i^3 | i <- [1..n]]             -- funcional: describe el resultado
sumaCubos' 0 = 0
sumaCubos' n = n^3 + sumaCubos' (n - 1)           -- recursión
```

## Funciones de orden superior (examen)
Reciben o devuelven funciones. Ventaja: **reutilizar** un patrón de recorrido cambiando solo la operación.
```haskell
map (*2) [1,2,3]          -- [2,4,6]
filter even [1..10]       -- [2,4,6,8,10]
foldr (+) 0 [1,2,3]       -- 6
aplicaDos f x = f (f x)   -- aplicaDos (+3) 1 = 7
```
En Ruby: `(1..5).map { |x| x * 2 }` → `[2, 4, 6, 8, 10]` (examen).

## ML y Scheme
**Suma de una lista (ejercicio de examen):**
```scheme
(define (sum-list lst)
  (if (null? lst) 0 (+ (car lst) (sum-list (cdr lst)))))
```
```sml
fun suma [] = 0
  | suma (x::xs) = x + suma xs;
```
- **Scheme** (dialecto de Lisp): notación prefija con paréntesis, tipado dinámico, `car` (cabeza), `cdr` (cola), `cons`.
- **ML**: tipado estático con **inferencia** (Hindley-Milner), coincidencia de patrones, `datatype` para uniones disyuntas.

## Recursión
- **Caso base** y **caso recursivo** que se acerca al base.
- ➕ **Recursión de cola:** la llamada recursiva es la última operación; el compilador la convierte en ciclo (sin crecer la pila).
```haskell
sumaAcc acc []     = acc
sumaAcc acc (x:xs) = sumaAcc (acc + x) xs
```
- ➕ Máximo común divisor (Euclides): `mcd x 0 = x`; `mcd x y = mcd y (x mod y)`. `mcd 12 18 → mcd 18 12 → mcd 12 6 → mcd 6 0 = 6`.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Programación imperativa - Programación funcional.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/ML.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
