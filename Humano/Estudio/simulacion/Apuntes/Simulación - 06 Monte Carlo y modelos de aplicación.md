---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2.md"]
tags: [dos-cerebros, ia, apunte, simulacion]
---
# Simulación de Sistemas · 06 Monte Carlo y modelos de aplicación

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 06 Monte Carlo y modelos de aplicación - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 06 Monte Carlo y modelos de aplicación - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 06 Monte Carlo y modelos de aplicación - Soluciones|Soluciones]]

## Método de Monte Carlo
Estimar una cantidad **repitiendo un experimento aleatorio** muchas veces y promediando. Base: la **ley de los grandes números** (el promedio se acerca al valor esperado al crecer n). El error disminuye como `1/√n`.

## Cálculo de π
Generar puntos `(x, y)` con x, y ~ U(0, 1) y ver si caen dentro del **cuarto de círculo**: `x² + y² ≤ 1`.
El área del cuarto de círculo es π/4 y la del cuadrado 1, así que:
`π ≈ 4 · (puntos dentro) / (puntos totales)`.
➕ Ejemplo: de 1000 puntos, 787 caen dentro → π ≈ 3,148.
```python
import random
n = 100_000
dentro = sum(1 for _ in range(n) if random.random()**2 + random.random()**2 <= 1)
print(4 * dentro / n)
```

### ➕ La aguja de Buffon (consigna de la hoja rayada)
La clase pidió traer una hoja con rayas verticales separadas el largo de un alfiler: es el experimento de **Buffon**. Si se lanza una aguja de largo L sobre líneas separadas d (L ≤ d), la probabilidad de que cruce una línea es `2L / (π d)`. Con L = d: `π ≈ 2n / cruces`. Ejemplo: 100 lanzamientos y 64 cruces → π ≈ 3,125.

## Modelos de aplicación
### Colas (líneas de espera) ➕
Elementos: llegadas (tiempo entre llegadas, a menudo exponencial), servicio (tiempo de atención), número de servidores, disciplina (primero en llegar, primero en ser atendido). Notación de Kendall: **M/M/1** (llegadas y servicio exponenciales, 1 servidor).
Fórmulas M/M/1 para comprobar la simulación, con λ llegadas y μ servicios por unidad de tiempo (λ < μ):
`ρ = λ/μ` (utilización), `L = ρ/(1 − ρ)` (clientes en el sistema), `W = 1/(μ − λ)` (tiempo en el sistema).
Ejemplo: λ = 4/h, μ = 5/h → ρ = 0,8, L = 4 clientes, W = 1 hora.
Simulación manual: generar tiempos de llegada y servicio con la transformada inversa y llevar una tabla con llegada, inicio, fin, espera.

### Inventario ➕
Decidir **cuándo** pedir (punto de reorden) y **cuánto** (cantidad de pedido) ante demanda y tiempo de entrega aleatorios, minimizando costos de pedido, mantenimiento y faltante. Se simulan los días: demanda generada → actualizar inventario → si baja del punto de reorden, pedir → registrar costos.

### Inversiones ➕
Simular rendimientos aleatorios (por ejemplo, normales con media y desviación estimadas) para obtener la **distribución** del valor futuro y el riesgo (probabilidad de pérdida), en lugar de un solo valor esperado.

La clase cita como referencia un libro de **modelos estocásticos** (autor mencionado sin datos completos en la nota).

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
