---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Tema 2.md"]
tags: [dos-cerebros, ia, apunte, simulacion]
---
# Simulación de Sistemas · 03 Números pseudoaleatorios y generadores congruenciales

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Soluciones|Soluciones]]

## Aleatoriedad
La aleatoriedad existe de forma intrínseca en muchos fenómenos y la mejor manera de expresarla es con **números**. Formas de obtener números aleatorios:
- **Medir un fenómeno fortuito** (ruido térmico, desintegración radiactiva): requiere equipo que garantice que es aleatorio y que lo mida.
- **Comprarlos:** tablas publicadas (la RAND Corporation publicó en 1955 *A Million Random Digits*).
- **Generarlos con fórmulas:** números **pseudoaleatorios**, el objeto del curso.

## Pseudoaleatorios
Números generados por una **fórmula recursiva** determinista que **parecen** aleatorios y cumplen ciertas condiciones. Requisitos de la fórmula: **sencilla**, **implementable** (programable) y de **bajo consumo** de recursos; permiten **reproducir** un experimento (misma semilla → misma secuencia), lo que es una ventaja.

Propiedades que deben cumplir los números `Rᵢ ∈ [0, 1)`:
- **Uniformidad:** todos los valores igualmente probables.
- **Independencia:** un número no permite predecir el siguiente.
➕ Además: **periodo largo** (cuántos números antes de repetirse).

> [!warning] Corrección
> El apunte dice «independencia e **informalidad**» y «los generadores más importantes son **concurrentes**»: son **uniformidad** y generadores **congruenciales**.

## Generador congruencial mixto (lineal)
`X(n+1) = (a · X(n) + c) mod m`, con `R(n) = X(n) / m`
- `X₀`: **semilla**; `a`: constante **multiplicativa**; `c`: constante **aditiva**; `m`: **módulo**.
El periodo es como máximo m.

### Condiciones de periodo completo (Hull–Dobell)
1. **c y m primos entre sí** (no comparten factores primos).
2. **Todo primo que divide a m divide a (a − 1).**
3. **Si m es múltiplo de 4, (a − 1) también.**

Ejemplo de clase: `a = 5, c = 7, m = 8`:
1. 7 = 7; 8 = 2·2·2 → sin factores comunes ✓.
2. El único primo que divide a 8 es 2; a − 1 = 4 es divisible por 2 ✓.
3. 8 es múltiplo de 4 y 4 también ✓.
➕ Con `X₀ = 4`: 4 → (5·4+7) mod 8 = 3 → 6 → 5 → 0 → 7 → 2 → 1 → 4… **periodo 8** (completo).
Rᵢ = 3/8, 6/8, 5/8, 0, 7/8, 2/8, 1/8, 4/8 = 0,375; 0,75; 0,625; 0; 0,875; 0,25; 0,125; 0,5.

## Generador congruencial multiplicativo
`X(n+1) = (a · X(n)) mod m` (es el mixto con c = 0). Nunca alcanza periodo m (el 0 no puede aparecer, porque se repetiría para siempre).

Propiedades vistas en clase para módulo decimal `m = 10ᵈ`:
1. La **semilla X₀ debe ser impar**, no divisible entre 2 ni 5: relativamente prima con m.
2. El **multiplicador** se obtiene con `a = 200t ± p`, con `t` entero ≥ 0 y `p ∈ {3, 11, 13, 19, 21, 27, 29, 37, 53, 59, 61, 67, 69, 77, 83, 91}`.
➕ Así se logra el periodo máximo, que para módulos grandes (d ≥ 5) es `5 · 10^(d−2)`. Para módulo binario `m = 2ᵏ`: X₀ impar y `a = 8t ± 3`, periodo máximo `m / 4`.

> [!warning] Corrección
> La foto de la pizarra llama a `a` «constante aditiva»; en el multiplicativo **no hay** constante aditiva: `a` es la constante **multiplicativa**.

➕ Ejemplo: `m = 100` (d = 2), `a = 3` (t = 0, p = 3), `X₀ = 7`: 7 → 21 → 63 → 89 → 67 → 1 → 3 → 9 → 27 → 81 → 43 → 29 → 87 → 61 → 83 → 49 → 47 → 41 → 23 → 69 → 7. Periodo **20**, el máximo posible para m = 100 (con módulos tan pequeños el periodo se comprueba contando).

## ➕ Advertencias
- Un generador con periodo completo no es necesariamente bueno: hay que pasar las **pruebas estadísticas** (tema 04).
- Los generadores congruenciales con m pequeño muestran patrones (los puntos caen en pocos hiperplanos). Hoy se usa, por ejemplo, **Mersenne Twister** (periodo 2¹⁹⁹³⁷ − 1, en Python `random`) o PCG.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Tema 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
