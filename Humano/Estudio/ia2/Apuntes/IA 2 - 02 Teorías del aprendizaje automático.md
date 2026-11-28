---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: apunte
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, apunte, ia2]
---
# Inteligencia Artificial 2 · 02 Teorías del aprendizaje automático

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 02 Teorías del aprendizaje automático - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 02 Teorías del aprendizaje automático - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 02 Teorías del aprendizaje automático - Soluciones|Soluciones]]

> [!note] La fuente solo lista los títulos 1.1–1.8; todo el desarrollo es ampliación ➕.

## 1.1 ➕ Qué es aprender
**Definición de Mitchell:** un programa **aprende** de la experiencia **E** respecto de una tarea **T** y una medida de desempeño **P**, si su desempeño en T, medido por P, **mejora con E**.
Ejemplo: T = clasificar correos como spam, P = porcentaje de aciertos, E = correos etiquetados por el usuario.

## 1.2 ➕ Aprendizaje memorístico (rote learning)
Guardar resultados ya calculados para reutilizarlos sin recalcular (memoización, *caching*). Rápido pero **no generaliza**: solo sirve ante casos ya vistos. Ejemplo clásico: el programa de damas de Samuel guardaba evaluaciones de posiciones.

## 1.3 ➕ Aprendizaje por consejos (instrucción)
Un experto da una recomendación de alto nivel («controla el centro del tablero») que el sistema debe **operacionalizar**: traducirla a reglas o a una función de evaluación ejecutable.

## 1.4 ➕ Aprendizaje en la resolución de problemas
Mejorar la búsqueda con la experiencia: guardar **macrooperadores** (secuencias de pasos útiles), ajustar heurísticas, aprender qué reglas aplicar primero (*chunking* en SOAR).

## 1.5 ➕ Inducción: aprender a partir de ejemplos
Generalizar un concepto a partir de **ejemplos positivos y negativos**. Es la base del aprendizaje **supervisado**.
**Árboles de decisión (ID3):** elegir en cada nodo el atributo con mayor **ganancia de información**:
`Entropía(S) = − Σ pᵢ log₂ pᵢ`; `Ganancia(S, A) = Entropía(S) − Σ (|Sᵥ|/|S|) · Entropía(Sᵥ)`.
Ejemplo: 9 «sí» y 5 «no» → Entropía = −(9/14)log₂(9/14) − (5/14)log₂(5/14) ≈ **0,94**.
Riesgo: **sobreajuste** (memorizar ruido); se combate con poda, validación cruzada o más datos.

## 1.6 ➕ Aprendizaje basado en explicaciones (EBL)
Con una **teoría del dominio**, explica **por qué** un ejemplo es instancia del concepto y **generaliza la explicación** (no el ejemplo). Aprende de **un solo ejemplo**. Ejemplo: de una taza concreta deduce que lo esencial es «recipiente estable, liviano, con asa, que contiene líquido».

| | Inducción | EBL |
|---|---|---|
| Ejemplos | muchos | uno o pocos |
| Conocimiento previo | poco | teoría del dominio completa |
| Resultado | puede estar equivocado | correcto si la teoría lo es |

## 1.7 ➕ Descubrimiento y analogía
- **Descubrimiento:** encontrar regularidades sin que se indique qué buscar. AM (Lenat) proponía conceptos matemáticos; BACON redescubrió leyes físicas a partir de datos. Hoy: **aprendizaje no supervisado** (clustering).
- **Analogía:** transferir la solución de un problema conocido a uno nuevo semejante (átomo ↔ sistema solar). Base del **razonamiento basado en casos** (CBR).

## 1.8 ➕ Teoría formal del aprendizaje
**Aprendizaje PAC** (*probably approximately correct*, Valiant 1984): ¿cuántos ejemplos hacen falta para que, con probabilidad al menos `1 − δ`, la hipótesis tenga error menor que `ε`? Para un espacio de hipótesis finito H:
`m ≥ (1/ε) · (ln |H| + ln (1/δ))`.
Conclusión: cuanto más complejo el espacio de hipótesis, más ejemplos se necesitan. La **dimensión VC** extiende la idea a espacios infinitos.

## ➕ Tipos de aprendizaje hoy

| Tipo | Datos | Ejemplo |
|---|---|---|
| Supervisado | ejemplos con etiqueta | clasificar radiografías |
| No supervisado | sin etiqueta | segmentar clientes |
| Por refuerzo | recompensas por acciones | robot que aprende a caminar, AlphaGo |
| Semi y autosupervisado | pocas etiquetas o etiquetas creadas de los propios datos | modelos de lenguaje |

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
