---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 12 Programación lógica y Prolog

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 12 Programación lógica y Prolog - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones|Soluciones]]

## Idea
Los programas son **declarativos**: se describe **qué** se quiere (hechos y reglas lógicas) y un motor de inferencia busca **cómo** obtenerlo respondiendo consultas.

**Usos:** sistemas expertos (si a > b y b > c entonces a > c), diagnóstico, planificación, procesamiento de lenguaje natural.
**Lenguajes:** Prolog, Visual Prolog, Datalog (consultas sobre bases de datos), Mercury (lógico-funcional, tipado), Oz (multiparadigma).

## Lógica proposicional y de predicados ➕
Proposiciones verdaderas o falsas, conectivos (∧, ∨, ¬, →). Prolog usa **cláusulas de Horn**: `cabeza :- cuerpo1, cuerpo2.` significa `cuerpo1 ∧ cuerpo2 → cabeza`.

## Elementos de Prolog
- **Hechos:** `mujer(ana). varon(juan). ave(gallina).`
- **Reglas:** `pareja(X, Y) :- mujer(X), varon(Y).` (la coma es «y»; varias reglas para la misma cabeza son «o»).
- **Consultas:** `?- pareja(ana, X).` → `X = juan`.
- **Variables** empiezan con mayúscula o `_`; **átomos** con minúscula.

> [!warning] Corrección
> El apunte escribe `mujer (Ana)` y `pareja (x,y)`. En Prolog, `Ana` con mayúscula es una **variable** (el hecho diría «toda cosa es mujer») y `x, y` minúsculas son **constantes**. Debe ser `mujer(ana).` y `pareja(X, Y) :- …`, sin espacio antes del paréntesis.

## Cómo resuelve Prolog
1. **Unificación:** hacer iguales dos términos asignando variables (`padre(X, juan) = padre(pedro, Y)` → X = pedro, Y = juan).
2. **Resolución SLD:** toma la primera meta y busca, **en orden**, una cláusula cuya cabeza unifique; la reemplaza por su cuerpo.
3. **Backtracking:** si una meta falla, vuelve a la última elección y prueba la siguiente cláusula. Así aparecen soluciones alternativas (`;`).

## Ejercicio de examen: diagnóstico médico
```prolog
padece(pedro, gripe).      padece(pedro, hepatitis).
padece(juan, hepatitis).   padece(maria, gripe).
padece(carlos, intoxicacion).
sintoma(fiebre, gripe).    sintoma(cansancio, hepatitis).
sintoma(diarrea, intoxicacion).  sintoma(cansancio, gripe).
suprime(aspirina, fiebre). suprime(lomotil, diarrea).

alivia(F, E) :- sintoma(S, E), suprime(F, S).
deberia_tomar(P, F) :- padece(P, E), alivia(F, E).
tiene_sintoma(P, S) :- padece(P, E), sintoma(S, E).
```
Consultas:
- `?- padece(pedro, E).` → gripe; hepatitis.
- `?- padece(X, gripe).` → pedro; maria.
- `?- tiene_sintoma(pedro, S).` → fiebre; cansancio; cansancio.
- `?- tiene_sintoma(X, diarrea).` → carlos.
- `?- deberia_tomar(pedro, F).` → aspirina.
- `?- tiene_sintoma(juan, S), tiene_sintoma(maria, S).` → cansancio.

## Recursión y listas
```prolog
miembro(X, [X|_]).
miembro(X, [_|T]) :- miembro(X, T).

suma([], 0).
suma([H|T], S) :- suma(T, S1), S is H + S1.

mcd(X, 0, X) :- X > 0.
mcd(X, Y, R) :- Y > 0, Z is X mod Y, mcd(Y, Z, R).
```
`is` evalúa aritmética; `=` solo unifica (`X = 2 + 3` deja X como el término `2+3`).

## Forzar el backtracking (examen)
`fail` obliga a seguir buscando:
```prolog
?- member(X, [1, 2, 3]), write(X), fail.
% imprime 123 y luego responde false: todas las soluciones se recorren y al final falla
```
➕ Otro ejemplo: listar todos los pacientes con `padece(P, _), write(P), nl, fail.` El **corte** `!` hace lo contrario: impide volver atrás más allá de él.

➕ `member(X, [1, _, 3, _])` devuelve `X = 1 ; true ; X = 3 ; true` (las posiciones anónimas unifican con X sin darle valor).

## Divisibilidad (examen)
```prolog
divide(2, 6). divide(2, 12). divide(3, 6). divide(3, 12).
divide(6, N) :- divide(2, N), divide(3, N).
% ?- divide(2, X).  ?- divide(D, 6).  ?- divide(6, X). → 6; 12
```

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
