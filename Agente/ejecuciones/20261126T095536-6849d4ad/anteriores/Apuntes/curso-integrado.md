---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: apunte
ejecucion: 20261120T181712-dfbe4367
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, apunte]
---
# Inteligencia Artificial 2: apunte integrado por unidades

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/ia2/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/ia2/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/ia2/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/ia2/Soluciones/curso-integrado|Soluciones]]

## Alcance y procedencia

La única fuente de la materia es [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]. Contiene el temario (cuatro unidades), la forma de evaluación, fechas históricas de parciales y una definición breve de IA. Casi todo el desarrollo conceptual que sigue **no está en la fuente**: se marca como **Propuesta de IA pendiente de contrastar** y debe verificarse con las diapositivas y el libro indicado por el docente (la fuente menciona «sistemas expertos cap18/21»).

## Definición registrada en clase

> La IA es un campo de estudio de las ciencias de la computación que sigue la meta de hacer que una computadora razone de manera similar a un humano. — [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial#Qué es Inteligencia Artificial]]

**Propuesta de IA pendiente de contrastar:** la literatura suele distinguir cuatro enfoques: pensar como humanos (modelado cognitivo), actuar como humanos (prueba de Turing), pensar racionalmente (lógica) y actuar racionalmente (agentes racionales). La definición de clase corresponde al primero; conviene saber ubicarla.

## Unidad 1. Aprendizaje

Temario: 1.1 a 1.9 de [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial#Contenido]].

**Propuesta de IA pendiente de contrastar:**

| Tema | Idea central | Ejemplo |
|---|---|---|
| 1.1 Qué es aprender | Un sistema aprende si mejora su desempeño en una tarea T, medido por P, gracias a la experiencia E (definición de Mitchell). | Un filtro de spam que mejora su precisión con más correos etiquetados. |
| 1.2 Aprendizaje memorístico | Almacenar resultados ya calculados para reutilizarlos (*caching*, memoización). No generaliza. | Guardar valores de posiciones de ajedrez ya evaluadas. |
| 1.3 Por consejos | Un experto entrega una recomendación de alto nivel que el sistema traduce a reglas operativas. | «Controla el centro» convertido en una función de evaluación. |
| 1.4 En resolución de problemas | Mejorar la búsqueda con la experiencia: macrooperadores, ajuste de heurísticas. | Guardar secuencias de movimientos útiles. |
| 1.5 Inducción (a partir de ejemplos) | Generalizar una regla o concepto desde ejemplos positivos y negativos. | Árboles de decisión (ID3) a partir de una tabla. |
| 1.6 Basado en explicaciones (EBL) | Con una teoría del dominio, explicar por qué un ejemplo es instancia del concepto y generalizar esa explicación con un solo ejemplo. | Deducir qué rasgos de una «taza» son esenciales. |
| 1.7 Descubrimiento y analogía | Encontrar regularidades sin objetivo dado (AM, BACON) o transferir soluciones de un dominio conocido a otro. | Analogía sistema solar–átomo. |
| 1.8 Teoría formal | Marco PAC (*probably approximately correct*): cuántos ejemplos bastan para aprender con error ε y confianza 1−δ. | Cotas de muestras según la complejidad de la hipótesis. |
| 1.9 Redes neuronales y algoritmos genéticos | Ajustar pesos por gradiente (retropropagación) o evolucionar una población de soluciones por selección, cruce y mutación. | Perceptrón; optimización con AG. |

**Diferencia clave para examen (propuesta de IA):** inducción necesita muchos ejemplos y poca teoría; EBL necesita una teoría del dominio y pocos ejemplos.

## Unidad 2. Conocimiento y razonamiento

Temario: 2.1 a 2.5.1 (2.5.2 está vacío en la fuente).

**Propuesta de IA pendiente de contrastar:**

- **Cláusulas de Horn:** disyunción con a lo sumo un literal positivo; equivale a reglas `A ∧ B → C`. Permiten inferencia eficiente por **encadenamiento hacia adelante** (de hechos a conclusiones) y **hacia atrás** (de la meta a los hechos), base de Prolog.
- **Mantenimiento de una base de conocimiento dinámica:** cuando un hecho cambia, hay que retirar conclusiones que dependían de él. Los sistemas de mantenimiento de la verdad (TMS/JTMS) guardan justificaciones para hacerlo.
- **Sistemas expertos basados en reglas:** base de conocimiento (reglas SI–ENTONCES), base de hechos (memoria de trabajo), motor de inferencia, módulo de explicación e interfaz. Ejemplos clásicos: MYCIN (diagnóstico), DENDRAL (química).
- **Aprendizaje de reglas proposicionales:** inducir reglas `SI condiciones ENTONCES clase` a partir de datos (por ejemplo, cobertura secuencial).

## Unidad 3. Razonamiento con incertidumbre

Temario: 3.1 a 3.7. La fuente escribe «interferencia»; el término usual es **inferencia** probabilística (posible error de transcripción, verificar).

**Propuesta de IA pendiente de contrastar:**

- Probabilidad condicional: `P(A|B) = P(A ∧ B) / P(B)`.
- Teorema de Bayes: `P(H|E) = P(E|H) · P(H) / P(E)`.
- **Red bayesiana:** grafo dirigido acíclico; cada nodo tiene una tabla de probabilidad condicional dados sus padres. La conjunta se factoriza: `P(X1..Xn) = Π P(Xi | Padres(Xi))`.
- **Patrones de inferencia:** causal (de causa a efecto), diagnóstica (de efecto a causa), intercausal o *explaining away* (dos causas compiten por explicar un efecto observado).
- **Separación-d:** criterio gráfico para saber si dos variables son independientes dada la evidencia. Cadena `A→B→C` y bifurcación `A←B→C` se bloquean si B es observado; el colisionador `A→B←C` se bloquea si **ni B ni sus descendientes** son observados.
- **Evidencia con incertidumbre:** evidencia virtual o probabilística (regla de Jeffrey) cuando la observación misma no es segura.

## Unidad 4. Aplicaciones y herramientas

Temario: 4.1 a 4.8. **Propuesta de IA pendiente de contrastar:**

- **Algoritmos genéticos:** representación (cromosoma), función de aptitud, selección (ruleta, torneo), cruce, mutación, reemplazo.
- **Machine learning:** supervisado (clasificación, regresión), no supervisado (agrupamiento), por refuerzo (recompensas).
- **Deep learning:** redes con muchas capas; convolucionales para imágenes, recurrentes/transformers para secuencias.
- **Visión artificial, PLN, robótica:** áreas de aplicación; ver también las materias [[Humano/Estudio/npl/00 - Mapa de estudio|PLN]] y [[Humano/Estudio/robotica/00 - Mapa de estudio|Robótica]] de esta bóveda.
- **Herramientas:** Python (scikit-learn, TensorFlow, PyTorch), Prolog, CLIPS para sistemas expertos.

## Organización del curso (registro histórico)

Según [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]: grupos de 3 a 4 estudiantes; elegir un área en dos semanas; proyecto aplicado al mundo real.

| Parcial | Componentes |
|---|---|
| Primero | Examen 50 %, exposición 40 % (teoría de aprendizaje 20 %, práctica de aprendizaje 20 %), investigación individual 10 % |
| Segundo | Examen 40 %, grupal: exposición teórica 20 %, exposición de herramienta 20 %, defensa del proyecto 20 % |

Las fechas de la fuente (17/10, 12/12, 19/12, 26/12) son **calendario histórico**, no fechas vigentes. Para el examen la nota indica «las dos diapos» y «sistemas expertos cap18/21»; no se dispone de esas diapositivas.

## Información que falta

- Diapositivas de clase y capítulos 18 y 21 del libro de referencia (no identificado).
- Contenido de 2.5.2 (vacío).
- Ningún ejemplo resuelto en la fuente: los ejemplos de este apunte son propuestas de IA.

## Fuentes registradas

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
