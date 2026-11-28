---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T093911-7d9357da
fuentes: ["Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw.md", "Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 10 Lemas de bombeo

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - Práctica|Práctica]] · [[Humano/Estudio/automatas/Simulacros/Autómatas - Simulacro|Simulacro]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - Soluciones|Soluciones]]

Los lemas de bombeo sirven para **demostrar que un lenguaje NO es** regular (o libre de contexto). No sirven para demostrar que sí lo es.

## Lema de bombeo para lenguajes regulares
Si L es regular, existe n ∈ ℕ tal que toda `z ∈ L` con `|z| ≥ n` se puede escribir `z = uvw` con:
1. `|uv| ≤ n`, 2. `|v| ≥ 1`, 3. `u vⁱ w ∈ L` para todo `i ≥ 0`.

Intuición: un AFD con n estados que lee una cadena de longitud ≥ n repite algún estado; el tramo entre las dos visitas (v) es un ciclo que se puede recorrer cuantas veces se quiera.

### Esquema de demostración (por contradicción)
1. **Suponer que L es regular**; sea n la constante.
2. Elegir una z ∈ L con |z| ≥ n (bien elegida, dependiente de n).
3. Para **toda** división `uvw` que cumpla 1 y 2, encontrar un i con `u vⁱ w ∉ L`.
4. Contradicción: L no es regular.

### Ejemplo: `L = {aᵏbᵏ : k ≥ 0}`
z = `aⁿbⁿ`. Como `|uv| ≤ n`, v solo contiene a: `v = aᵖ`, p ≥ 1. Con i = 2: `aⁿ⁺ᵖbⁿ ∉ L`. No es regular.

### Ejemplo de clase: cuadrados perfectos `L = {aᵐ : m es cuadrado}`
z = `a^{n²}`. Bombear con i = 2 da longitud `n² + |v|` con `1 ≤ |v| ≤ n`, así que `n² < n² + |v| ≤ n² + n < (n + 1)² = n² + 2n + 1`. La longitud cae **estrictamente entre dos cuadrados consecutivos**: no es cuadrado. (Es lo que el dibujo anota como «el cuadrado creado debe ser menor al siguiente cuadrado» y «q es menor a 2n + 1».)

## Lema de bombeo para lenguajes libres de contexto
Si L es libre de contexto, existen c, d ∈ ℕ tales que toda `z ∈ L` con `|z| ≥ c` se escribe `z = uvwxy` con:
1. `|vwx| ≤ d`, 2. `|vx| ≥ 1`, 3. `u vⁱ w xⁱ y ∈ L` para todo `i ≥ 0`.

Intuición: en un árbol de análisis alto, algún no terminal se repite en un camino; el subárbol entre ambas apariciones se puede repetir (bombeando v y x a la vez).

### Ejemplo: `L = {aᵏbᵏcᵏ}`
z = `aᵈbᵈcᵈ`. Como `|vwx| ≤ d`, vwx toca **a lo sumo dos** de los tres bloques. Al bombear (i = 2) crecen como máximo dos tipos de letra y el tercero queda igual: la cadena sale de L. Hay que revisar **todos los casos** de dónde cae vwx (solo a, a y b, solo b, b y c, solo c); el dibujo de clase anota que un sexto caso no existe porque vwx no puede abarcar los tres bloques (superaría d).

## ➕ Errores frecuentes
- Elegir uno mismo la división uvw: hay que refutar **todas** las divisiones posibles.
- Elegir z sin depender de n (por ejemplo `a⁵b⁵`).
- Creer que cumplir el lema demuestra regularidad: hay lenguajes no regulares que lo cumplen.

## Fuentes originales

- [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]
- [[Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
