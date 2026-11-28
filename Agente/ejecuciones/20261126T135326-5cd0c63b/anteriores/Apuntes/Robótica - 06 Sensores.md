---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261126T094809-92d901f1
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, apunte, robotica]
---
# Robótica · 06 Sensores

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - Práctica|Práctica]] · [[Humano/Estudio/robotica/Simulacros/Robótica - Simulacro|Simulacro]] · [[Humano/Estudio/robotica/Soluciones/Robótica - Soluciones|Soluciones]]

## Para qué
Para trabajar con precisión y velocidad, el robot debe conocer **su propio estado** y el **del entorno**. Un **sensor** convierte una magnitud física en un valor medible (normalmente una señal eléctrica).

## Características
| Característica | Definición | Ejemplo (sensor de distancia) |
|---|---|---|
| **Rango** | dominio de valores que puede medir | 0,2 a 4 m |
| **Precisión** | error máximo esperado | ± 1 cm |
| **Sensibilidad** | cambio de salida por cambio de entrada | 10 mV por cm |
| **Resolución** | mínima variación de entrada que se aprecia en la salida | 1 mm |
| **Rapidez de respuesta** | tiempo en reflejar un cambio | 20 ms |
| **Repetibilidad** | error al repetir la misma medida | ± 2 mm |
➕ Precisión ≠ repetibilidad: un sensor puede dar siempre el mismo valor (repetible) pero desplazado del real (impreciso).

## Sensores internos (estado del robot)
- **Posición:** **encoders** y **resolvers** (los potenciómetros dan bajas prestaciones).
  - **Encoder óptico:** disco transparente con marcas opacas radiales equidistantes; un emisor y un receptor cuentan las marcas al girar.
  - ➕ **Incremental:** cuenta pulsos desde una referencia (pierde la posición si se apaga). **Absoluto:** cada posición tiene un código único.
  - ➕ Resolución: `360° / pulsos por vuelta`. Con 1024 pulsos: ≈ 0,35°; con lectura en cuadratura (×4): ≈ 0,088°.
- **Velocidad:** necesaria para el comportamiento dinámico; se realimenta al lazo de control del motor (➕ tacogeneradores o derivando la posición del encoder).
- **Aceleración:** con un sensor de fuerza y la masa conocida, por la segunda ley de Newton (`a = F / m`); ➕ hoy, acelerómetros MEMS e IMU.

## Sensores externos (entorno)
Detectan alcance, proximidad, contacto y fuerza; sirven para guiar al robot y manipular e identificar objetos.
- **Alcance (distancia):** mide la distancia a objetos. Los humanos lo hacen con **visión estereoscópica**; los robots con ultrasonido, infrarrojo, láser (**LiDAR**) o cámaras estéreo. Uso: navegación y evitar obstáculos.
- **Proximidad:** salida **binaria** que indica la **presencia** de un objeto dentro de un intervalo (➕ inductivos para metales, capacitivos, ópticos).
- **Contacto (táctiles):** información del contacto entre la mano y los objetos; sirve para localizar, reconocer y controlar la fuerza de agarre.
- **Fuerza y torsión:** miden las fuerzas de reacción entre piezas mecánicas, en una **articulación** (componentes de fuerza y par sobre ella) o en la **muñeca** (entre el último eslabón y la herramienta).

> [!warning] Corrección
> El texto de clase dice que los sensores de proximidad indican «la resistencia de un objeto»; es la **presencia** del objeto.

## ➕ Visión artificial
Cámaras más procesamiento de imágenes para reconocer piezas, medir y guiar: es el sensor externo más rico y el más usado hoy con técnicas de aprendizaje profundo.

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
