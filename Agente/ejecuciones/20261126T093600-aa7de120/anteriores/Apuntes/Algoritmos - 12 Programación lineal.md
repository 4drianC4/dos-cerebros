---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T093548-9c695d21
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 12 Programación lineal

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Simulacros/Algoritmos - Simulacro|Simulacro]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones|Soluciones]]

## Qué es
Técnica para **optimizar** (maximizar o minimizar) una **función objetivo lineal** sujeta a **restricciones lineales** (desigualdades o igualdades) y variables no negativas.

Componentes:
- **Variables de decisión** `x₁, x₂, …` (lo que se decide: cuánto producir).
- **Función objetivo** `Z = c₁x₁ + c₂x₂ + …`.
- **Restricciones** `a₁x₁ + a₂x₂ ≤ b` (recursos limitados).
- **No negatividad** `xᵢ ≥ 0`.

## Región factible y método gráfico (2 variables)
1. Dibujar cada restricción como recta y quedarse con el semiplano que la cumple.
2. La intersección es la **región factible** (un polígono convexo).
3. **Teorema fundamental:** si hay óptimo, está en un **vértice** de la región.
4. Evaluar Z en cada vértice (o desplazar la recta de Z) y elegir el mejor.

Casos especiales: región vacía (**infactible**), óptimo no acotado (**no acotado**), infinitas soluciones (Z paralela a un lado).

## ➕ Ejemplo resuelto
Una fábrica produce mesas (x) y sillas (y). Ganancia: 30 por mesa, 20 por silla.
Restricciones: carpintería `2x + y ≤ 100`; acabado `x + y ≤ 80`; `x, y ≥ 0`.
Vértices: (0,0) → 0; (50,0) → 1500; (0,80) → 1600; intersección `2x + y = 100`, `x + y = 80` → (20, 60) → 30·20 + 20·60 = **1800**.
Óptimo: 20 mesas y 60 sillas, Z = 1800.

## Método simplex
Para más de dos variables. Se pasa a **forma estándar** agregando **variables de holgura** (`2x + y + s₁ = 100`). El simplex recorre **vértices adyacentes** de la región factible, mejorando Z en cada paso, hasta que ningún vecino es mejor.

➕ Pasos en tabla:
1. Tabla inicial con holguras como variables básicas.
2. **Variable que entra:** la de coeficiente más negativo en la fila de Z (maximización).
3. **Variable que sale:** menor cociente `b / coeficiente positivo` de la columna que entra.
4. Pivotear (Gauss-Jordan) y repetir hasta que no haya coeficientes negativos en la fila de Z.

En la práctica es muy eficiente, aunque su peor caso es exponencial; ➕ existen métodos de punto interior de tiempo polinomial.

## ➕ Relación con otros temas
- El flujo máximo (tema 10) puede escribirse como un programa lineal.
- **Dualidad:** todo PL tiene un dual cuyo óptimo coincide; el teorema max-flujo/min-corte es un caso de dualidad.
- Si las variables deben ser enteras, es **programación entera**, mucho más difícil (NP-difícil).

## Aplicaciones
Mezcla de productos, dietas, transporte, asignación de personal, planificación de producción.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
