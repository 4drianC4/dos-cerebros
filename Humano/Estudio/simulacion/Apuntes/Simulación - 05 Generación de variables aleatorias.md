---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias.md"]
tags: [dos-cerebros, ia, apunte, simulacion]
---
# Simulación de Sistemas · 05 Generación de variables aleatorias

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 05 Generación de variables aleatorias - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 05 Generación de variables aleatorias - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones|Soluciones]]

## Objetivo
Transformar números `R ~ U(0, 1)` en valores de la distribución que modela el sistema (tiempos exponenciales, demandas de Poisson, etc.).

## Transformada inversa (TI) ➕
Si F es la función de distribución acumulada, se genera `x = F⁻¹(R)`.

| Distribución | F(x) | Generador |
|---|---|---|
| Uniforme U(a, b) | (x − a)/(b − a) | `x = a + (b − a)·R` |
| Exponencial (λ) | 1 − e^(−λx) | `x = −(1/λ)·ln(1 − R)` (o `−ln R / λ`) |
| Discreta (tabla) | acumulada por saltos | elegir el valor cuyo intervalo acumulado contiene R |
Ejemplo: λ = 2 clientes por minuto, R = 0,3 → `x = −0,5 · ln 0,7 ≈ 0,178` minutos.
Ejemplo discreto: demanda 0, 1, 2 con probabilidades 0,2; 0,5; 0,3 → acumuladas 0,2; 0,7; 1,0. R = 0,65 → demanda **1**.

## Método de rechazo (R) ➕
Para densidades sin inversa sencilla. Con f(x) en [a, b] acotada por M:
1. Generar R₁, R₂.
2. Candidato `x = a + (b − a)·R₁`.
3. **Aceptar** x si `R₂ ≤ f(x) / M`; si no, rechazar y volver a 1.
La eficiencia es el área bajo f dividida por el área del rectángulo (b − a)·M.

## Método de composición (de mezclas)
Para una f(x) que se puede dividir en **subáreas**, cada una con una forma sencilla. Pasos (de clase):
1. Tener la función f(x) y dividirla en **subáreas**.
2. Determinar la subfunción **fᵢ(x)** de cada subárea.
3. Reexpresar f(x) en términos de las fᵢ(x) y sus subáreas: `f(x) = Σ pᵢ · fᵢ(x)`, donde `pᵢ` es el área (probabilidad) de cada parte.
4. Generar **R₁ y R₂**.
5. Relacionar gráficamente las subfunciones con las **áreas acumuladas** de las subáreas.
6. Con **R₁** escoger la fᵢ(x) cuyo intervalo acumulado contiene a R₁.
7. A la fᵢ(x) elegida aplicarle **transformada inversa y/o rechazo** usando R₂. Repetir cuantas veces sea necesario.

➕ **Ejemplo resuelto:** f(x) triangular simétrica en [0, 2] con pico en x = 1: `f(x) = x` en [0, 1] y `2 − x` en [1, 2]. Cada mitad tiene área 1/2 → p₁ = p₂ = 0,5.
- f₁(x) = 2x en [0, 1] → `F₁ = x²` → `x = √R₂`.
- f₂(x) = 2(2 − x) en [1, 2] → `x = 2 − √(1 − R₂)`.
Con R₁ = 0,3 (< 0,5) → f₁; R₂ = 0,49 → **x = 0,7**. Con R₁ = 0,8 → f₂; R₂ = 0,36 → x = 2 − √0,64 = **1,2**.

> [!note] Los gráficos de las subáreas están en las fotos de la clase (carpeta images); este ejemplo reproduce el procedimiento con una función propia.

## ➕ Otras técnicas
- **Convolución:** sumar variables (Erlang = suma de exponenciales; normal aproximada sumando 12 uniformes y restando 6).
- **Box-Muller** para la normal: `Z = √(−2 ln R₁)·cos(2πR₂)`.
- **Poisson:** contar cuántas llegadas exponenciales caben en una unidad de tiempo.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
