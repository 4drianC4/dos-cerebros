---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261109T025352-16495977
fuentes: ["Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer.md"]
tags: [dos-cerebros, ia, apunte]
---
# Divide para vencer

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/00 - Mapa de estudio|Mapa de estudio]]

---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: inicializacion-asistida
fuentes: ["Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer.md"]
tags: [dos-cerebros, apunte, concepto]
---
# Divide para vencer

> [!warning] Tarjeta inicial propuesta por IA
> No es una definición exhaustiva ni una revisión completa de la fuente.

## Recupera antes de consultar

Explica qué hace la combinación de MergeSort y qué supone sobre las dos sublistas que recibe.

## Orientación de lectura

La estrategia se organiza en dividir un problema, resolver subproblemas y combinar sus resultados. La fuente propone búsqueda binaria y ordenamiento como ejemplos. [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Concepto principal:]] [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Ejemplos]]

## Contenido íntegro de la fuente principal

El siguiente bloque reproduce el texto Markdown entregado. Su categoría es **fuente preexistente, autoría no verificada**; no equivale a una validación humana de su contenido. Original de respaldo: [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer]].

### Concepto principal

> A diferencia de la búsqueda exhaustiva que explora todo de golpe, esta estrategia consiste en descomponer un problema grande en subproblemas más pequeños que sean de la misma naturaleza. Al resolver estos subproblemas más sencillos, podemos reconstruir la solución del problema original.
> Esta estrategia sigue siempre tres pasos fundamentales:

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Concepto principal:]]

### 1. Dividir

> partir el problema en subproblemas más pequeños

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#1. Dividir]]

### 2. Vencer

> Resolver los subproblemas de forma recursiva. Si el subproblema ya es muy pequeño, se llega a un caso base que se resuelve directamente.

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#2. Vencer]]

### 3. Combinar

> Juntar las respuestas de los subproblemas para obtener la solución final.

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#3. Combinar]]

### Ejemplos

**Búsqueda Binaria**

> En una lista que ya está ordenada, miramos el elemento central. Si no es el que buscamos, descartamos la mitad de la lista y repetimos el proceso en la otra mitad.

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Búsqueda Binaria]]

**Algoritmos de ordenamiento**

> Como MergeSort o QuickSort.

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Algoritmos de ordenamiento]]

**Criterios de divisibilidad**

> Verificar si un número muy grande es divisible entre 11, reduciéndolo sucesivamente sumando parejas de dígitos hasta que queda un número de máximo 2 dígitos fáciles de evaluar.

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Criterios de divisibilidad]]

### Pregunta y respuesta preexistentes

> Pensando en el algoritmo MergeSort (donde dividimos una lista desordenada a la mitad sucesivamente hasta que nos quedan elementos individuales aislados). ¿Cuál crees que es el trabajo exacto que debe realizar la fase de Combinar para que al final toda la lista quede ordenada?

Respuesta presentada en azul en el original, cuya autoría no está verificada:

> En la fase de combinación en MergeSort es que toma dos sublistas que ya están ordenadas internamente, al estar ordenadas, el algoritmo solo necesita comparar el primer elemento de cada sublista, tomar el más pequeño, colocarlo en la lista final y avanzar. Como los dientes de una cremallera al cerrarse.

[[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Pregunta]]

## Ejemplo paso a paso de combinación — propuesta de IA

**Explicación propuesta por IA, pendiente de revisión humana.** Los valores y el desarrollo siguientes son una elaboración nueva para ilustrar la combinación descrita en la fuente; el ejemplo numérico no aparece en el original. [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Pregunta]]

Se reciben dos sublistas ya ordenadas: izquierda `[1,4]` y derecha `[2,3]`. La salida empieza vacía: `[]`. En cada comparación se consideran los primeros elementos que todavía no se han utilizado.

1. Comparamos `1` con `2`. Tomamos `1` y avanzamos en la izquierda. Salida: `[1]`; pendientes: izquierda `[4]`, derecha `[2,3]`.
2. Comparamos `4` con `2`. Tomamos `2` y avanzamos en la derecha. Salida: `[1,2]`; pendientes: izquierda `[4]`, derecha `[3]`.
3. Comparamos `4` con `3`. Tomamos `3` y avanzamos en la derecha. Salida: `[1,2,3]`; pendientes: izquierda `[4]`, derecha `[]`.
4. La derecha se agotó. Añadimos el elemento restante de la izquierda, `4`. Salida final: `[1,2,3,4]`.

La combinación conserva todos los elementos y produce una sola lista ordenada. El supuesto de partida es que ambas sublistas están ordenadas internamente.

## Relaciones propuestas

- [[Humano/Estudio/algoritmos/Apuntes/Concepto - Programacion dinamica]]
- [[Humano/Estudio/algoritmos/Apuntes/Concepto - Busqueda y ordenamiento]]

## Estudiar y practicar

- [[Humano/Estudio/algoritmos/Apuntes/curso-integrado|Apuntes del curso]]
- [[Humano/Estudio/algoritmos/Practicas/curso-integrado|Practicas del curso]]
- [[Humano/Estudio/algoritmos/Simulacros/curso-integrado|Simulacros del curso]]
- [[Humano/Estudio/algoritmos/Soluciones/curso-integrado|Soluciones del curso]]

## Alcance y revisión pendiente

La fuente principal fue entregada como texto Markdown y no contiene referencias visuales que requieran revisión en ese texto. No se realizó una transcripción visual. Los enlaces existentes se conservan como navegación; sus destinos no se han verificado ni integrado. El resto del paquete se mantiene como contexto y no se declara integrado en su totalidad. Este apunte y el ejemplo añadido siguen pendientes de revisión humana.

## Fuente registrada

- [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer]]

[[Humano/Estudio/algoritmos/00 - Mapa de estudio|Volver al mapa]]

## Fuentes registradas

- [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
