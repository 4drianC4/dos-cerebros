---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Tema 3.md"]
tags: [dos-cerebros, ia, apunte, simulacion]
---
# Simulación de Sistemas · 04 Pruebas estadísticas de números aleatorios

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 04 Pruebas estadísticas de números aleatorios - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 04 Pruebas estadísticas de números aleatorios - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 04 Pruebas estadísticas de números aleatorios - Soluciones|Soluciones]]

## Qué se prueba
Que los números generados se comporten como una **muestra de U(0, 1)**:
- **Uniformidad:** pruebas de **promedios** y de **frecuencias (χ²)**; ➕ Kolmogorov-Smirnov.
- **Independencia:** prueba de **series**; ➕ corridas (rachas), póker, huecos.
Se trabaja con **muestra** (los números generados) y **población** (la distribución teórica).

**Distribución uniforme U(0, 1):**
`f(x) = 1` si 0 ≤ x ≤ 1 (0 en otro caso); `F(x) = x` en [0, 1]. Media `1/2`, varianza `1/12`.

## Esquema de toda prueba de hipótesis ➕
- **H₀:** los números son uniformes (o independientes). **H₁:** no lo son.
- Calcular un **estadístico** con la muestra y compararlo con un **valor crítico** de tablas para un nivel de significancia **α** (habitualmente 0,05).
- Si el estadístico cae en la zona de rechazo, se rechaza H₀; si no, **no hay evidencia** para rechazarla (no «se demuestra» la uniformidad).

## Prueba de promedios ➕
`Z₀ = (x̄ − 1/2) · √n / √(1/12)`. Si `|Z₀| < Z(α/2)` (1,96 para α = 0,05), no se rechaza que la media sea 1/2.
Ejemplo: n = 100, x̄ = 0,53 → `Z₀ = 0,03 · 10 / 0,2887 = 1,04 < 1,96` → no se rechaza.

## Prueba de frecuencias (χ², uniformidad)
Idea clave: comparar **frecuencias**.
- **Frecuencia esperada:** `FE = n / k` (ejemplo de clase: 10 naranjas en 2 partes = 5 por parte).
- **Frecuencia observada:** `FOᵢ`, cuántos números caen en el intervalo i (1 ≤ i ≤ k).

Pasos:
1. Tener la muestra y su tamaño n.
2. Calcular `FE = n / k` (k intervalos iguales en [0, 1)).
3. Contar las `FOᵢ`.
4. Calcular el estadístico: `χ²₀ = Σ (FOᵢ − FE)² / FE`.
5. Buscar el valor teórico `χ²(α, k − 1)` con nivel α y **k − 1 grados de libertad**.
6. Comparar ambos.
7. **Concluir:** si `χ²₀ < χ²(α, k−1)`, no se rechaza la uniformidad.

➕ Ejemplo: 20 números, k = 4 → FE = 5; FO = 6, 4, 3, 7 → `χ²₀ = (1 + 1 + 4 + 4)/5 = 2,0`; `χ²(0,05; 3) = 7,815` → no se rechaza.
➕ Regla práctica: FE ≥ 5 en cada intervalo.

## Prueba de series (independencia)
1. Formar **pares ordenados consecutivos** `(R₁,R₂), (R₂,R₃), …`: hay **n − 1** pares, que son el tamaño de la muestra.
2. Dividir el cuadrado unitario en **k × k** celdas: `FE = (n − 1) / k²`.
3. Contar `FOᵢⱼ`, los pares que caen en cada celda.
4. ➕ Calcular `χ²₀ = Σᵢ Σⱼ (FOᵢⱼ − FE)² / FE` y comparar con `χ²(α, k² − 1)`.
Si los números fueran dependientes (por ejemplo, a un número alto le sigue otro alto), los pares se concentrarían en ciertas celdas.

➕ Ejemplo de tamaño: n = 51 números, k = 5 → 50 pares, FE = 50 / 25 = 2 (algo bajo: convendría k = 3, FE ≈ 5,6).

## ➕ Prueba de corridas arriba y abajo
Se marca con + si el número es mayor que el anterior y − si es menor; una corrida es una racha de signos iguales. Con n números, el número esperado de corridas es `(2n − 1)/3` y la varianza `(16n − 29)/90`; se compara con Z. Muy pocas corridas indican tendencia; demasiadas, oscilación.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Tema 3]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
