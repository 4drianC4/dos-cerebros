---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación..md", "Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación.md"]
tags: [dos-cerebros, ia, apunte, simulacion]
---
# Simulación de Sistemas · 02 Proyecto de simulación - etapas y factores

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 02 Proyecto de simulación - etapas y factores - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 02 Proyecto de simulación - etapas y factores - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 02 Proyecto de simulación - etapas y factores - Soluciones|Soluciones]]

## Etapas
1. **Definición del sistema:** elementos, datos asociados, alcance, relaciones internas y objetivos del estudio.
2. **Colección de datos:** los datos que acompañan al sistema (tiempos entre llegadas, tiempos de servicio) ➕ y ajuste de distribuciones (prueba χ², tema 04).
3. **Modelo de simulación:** representación construida con los datos; puede tomar muchas formas (diagrama de flujo, red de colas, ecuaciones).
4. **Implementación:** programar e integrar el modelo.
5. **Validación:** comprobar que el modelo representa al sistema real.
6. **Experimentación:** correr escenarios y alternativas.
7. **Interpretación:** convertir los resultados en conclusiones con significado.
8. **Documentación:** manual técnico y de usuario, manual del modelo.

➕ **Verificación frente a validación:** **verificar** es comprobar que el programa implementa bien el modelo (no tiene errores); **validar** es comprobar que el modelo representa bien la realidad (comparar con datos históricos o con expertos).

## Factores a considerar
### Lenguajes
- **De propósito general:** Python, C, Java (flexibles; hay que programarlo todo).
- **Especializados:** **GPSS** (de varias generaciones atrás), ➕ SIMSCRIPT, SIMAN/Arena, y hoy AnyLogic, Simio, o bibliotecas como SimPy.

### Variables aleatorias
Los datos variables del sistema se modelan con distribuciones y se generan con los métodos de los temas 03 y 05.

### Diseño de experimentos
Planificar qué escenarios correr y cómo variar los factores para obtener la mayor información con el menor número de corridas (➕ diseños factoriales).

### Tamaño de la muestra
Número de **corridas** (réplicas). La confianza en los resultados depende de cuántas veces se ejecuta el modelo.
➕ Intervalo de confianza para la media con n réplicas: `x̄ ± t(α/2, n−1) · s / √n`. Para reducir el error a la mitad hay que **cuadruplicar** n.

### Condiciones iniciales: estado transitorio y estable
Al empezar (por ejemplo, con la cola vacía) el sistema pasa por un **estado transitorio** antes de llegar al **estado estable**. Para no sesgar los resultados:
- identificar el punto en que se estabiliza y **descartar** las observaciones del periodo transitorio (*warm-up*); o
- elegir condiciones iniciales cercanas al estado estable para que la transición sea corta.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación.]]
- [[Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
