---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: observaciones
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, observaciones, ia2]
---
# Inteligencia Artificial 2 · 05 Razonamiento probabilístico y redes bayesianas · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 05 Razonamiento probabilístico y redes bayesianas|Apunte]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones|Soluciones]]

## Ideas clave
- La probabilidad representa la **incertidumbre**. Regla del producto `P(A ∧ B) = P(A|B) P(B)`; probabilidad total `P(A) = Σ P(A|Bᵢ) P(Bᵢ)`.
- **Teorema de Bayes:** `P(H|E) = P(E|H) P(H) / P(E)`; actualiza la creencia en una hipótesis al observar evidencia.
- **Red bayesiana:** grafo dirigido acíclico; cada nodo tiene una tabla `P(X | padres)`. La conjunta es `∏ P(Xᵢ | padres(Xᵢ))`.
- Patrones: **cadena** `A → B → C` y **bifurcación** `A ← B → C` (A y C independientes dado B); **colisionador** `A → B ← C` (A y C independientes **hasta** que se observa B o un descendiente).

## Confusiones y errores frecuentes
- Confundir `P(E|H)` con `P(H|E)` (falacia del fiscal): una prueba muy sensible no implica alta probabilidad de enfermedad si la enfermedad es rara.
- Creer que observar un colisionador mantiene la independencia (la rompe: «explicación alternativa»).
- Olvidar normalizar.

## Lo que el original deja flojo
Ampliación del apunte. Los cálculos con Bayes y la conjunta de una red son los ejercicios típicos.

## Conexiones
- Tema 04: reglas inciertas. Tema 06: clasificadores bayesianos en ML.
- Robótica: localización probabilística.

## Autoevaluación rápida
1. Escribe el teorema de Bayes.
2. ¿Cuándo dos nodos de un colisionador dejan de ser independientes?
3. ¿Cuántos números necesita la tabla de un nodo booleano con 2 padres booleanos?

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
