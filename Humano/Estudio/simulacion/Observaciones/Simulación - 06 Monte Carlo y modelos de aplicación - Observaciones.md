---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: observaciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2.md"]
tags: [dos-cerebros, ia, observaciones, simulacion]
---
# Simulación de Sistemas · 06 Monte Carlo y modelos de aplicación · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 06 Monte Carlo y modelos de aplicación|Apunte]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 06 Monte Carlo y modelos de aplicación - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 06 Monte Carlo y modelos de aplicación - Soluciones|Soluciones]]

## Ideas clave
- **Monte Carlo:** estimar una cantidad repitiendo experimentos aleatorios y promediando. El error disminuye como `1/√n`.
- **π con puntos:** la proporción de puntos al azar en el cuadrado que caen dentro del cuarto de círculo estima `π/4`.
- **Aguja de Buffon:** con agujas de longitud `L ≤ d` (distancia entre líneas), `P(cruzar) = 2L/(πd)` → `π ≈ 2L·n/(d·cruces)`.
- **Colas:** llegadas y servicios aleatorios; para M/M/1, `ρ = λ/μ`, `L = ρ/(1 − ρ)`, `W = 1/(μ − λ)`, `Lq = ρ²/(1 − ρ)`, `Wq = ρ/(μ − λ)`. La simulación sirve cuando las fórmulas no aplican.
- **Inventario:** simular demanda y tiempos de entrega para elegir punto de reorden y cantidad. **Inversiones:** simular rendimientos para estimar riesgo y distribución del resultado.

## Confusiones y errores frecuentes
- Creer que con pocas repeticiones Monte Carlo da un resultado preciso.
- Aplicar las fórmulas de M/M/1 con `ρ ≥ 1` (la cola crece sin límite).
- Confundir `L` (clientes en el sistema) con `Lq` (en cola).

## Lo que el original deja flojo
La consigna de la hoja rayada (Buffon) es de clase; los modelos de colas, inventario e inversión los desarrolló el apunte.

## Conexiones
- Tema 05: generar llegadas y servicios. Tema 02: réplicas y tamaño de muestra.

## Autoevaluación rápida
1. ¿Cómo disminuye el error de Monte Carlo con `n`?
2. ¿Qué condición debe cumplir `ρ` en M/M/1?
3. ¿Qué estima la aguja de Buffon?

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
