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
# Autómatas y Lenguajes Formales · 12 Gramáticas de atributos, programas circulares y un compilador pequeño

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones|Soluciones]]

## Gramáticas de atributos
Asocian **atributos** a los símbolos de la gramática y **reglas** para calcularlos:
- **Sintetizados:** fluyen de los hijos hacia el padre (como el valor de una expresión).
- **Heredados:** fluyen del padre o los hermanos hacia un hijo (como el ambiente de declaraciones o el nivel de anidamiento).
En Haskell, un atributo heredado es un **parámetro** de la función del fold y uno sintetizado es su **resultado**; varios atributos se devuelven en tuplas.

➕ Ejemplo: valor de un número binario con fracción, o tipos en declaraciones (`int a, b, c;`, donde el tipo se hereda a cada variable).

## Programas circulares: el problema rep-min
Reemplazar todas las hojas de un árbol por el **mínimo** de todas ellas, en **un solo recorrido**. Ingenuamente harían falta dos pasadas (calcular el mínimo, luego reemplazar). Con evaluación perezosa se usa el resultado antes de calcularlo:
```haskell
repmin :: Arbol -> Arbol
repmin t = t' where
   (m, t') = recorre t m          -- m se usa como entrada y se produce como salida
   recorre (Hoja n)   mg = (n, Hoja mg)
   recorre (Nodo l r) mg = let (ml, l') = recorre l mg
                               (mr, r') = recorre r mg
                           in (min ml mr, Nodo l' r')
```
El mínimo es un atributo **sintetizado** que luego se **hereda** hacia todas las hojas. Funciona porque Haskell no evalúa `mg` hasta que hace falta.

## Un compilador pequeño
El libro construye un compilador de un lenguaje de expresiones con definiciones a código para una máquina abstracta de pila, combinando todo el curso:
1. **Análisis léxico** (tokens, tema 09).
2. **Análisis sintáctico** con combinadores (temas 07–08).
3. **Semántica** con un álgebra que genera código, con un ambiente heredado que guarda la posición de cada variable (temas 11–12).

➕ Ejemplo de esquema de código para `let x = 2 in x + 3`:
```
LDC 2      -- guarda x en la posición 0
STL 0
LDL 0      -- carga x
LDC 3
ADD
```

## Diseño de un analizador en siete pasos (capítulo 4 del libro)
1. Escribir una gramática del lenguaje.
2. Analizarla (ambigüedad, recursión izquierda, prefijos comunes).
3. Transformarla.
4. Decidir los tipos (sintaxis abstracta).
5. Construir el analizador básico con combinadores.
6. Añadir funciones semánticas.
7. Comprobar si se obtiene lo esperado (probar con ejemplos).
➕ Es la receta para cualquier ejercicio de examen de «construye un analizador para…».

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
