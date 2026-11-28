---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: apunte
ejecucion: 20261127T064252-420fbea2
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, apunte, ia2]
---
# Inteligencia Artificial 2 · 05 Razonamiento probabilístico y redes bayesianas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones|Soluciones]]

> [!note] Unidad 3 del temario (3.1–3.7), según [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial#Contenido]]. La fuente solo lista los títulos y escribe «interferencia» probabilística; el término es **inferencia**. Desarrollo ampliado ➕.

## 3.1 ➕ Repaso de probabilidad
- `0 ≤ P(A) ≤ 1`; `P(¬A) = 1 − P(A)`; `P(A ∨ B) = P(A) + P(B) − P(A ∧ B)`.
- **Condicional:** `P(A | B) = P(A ∧ B) / P(B)`.
- **Regla del producto:** `P(A ∧ B) = P(A | B) P(B)`.
- **Probabilidad total:** `P(B) = Σᵢ P(B | Aᵢ) P(Aᵢ)`.
- **Independencia:** `P(A ∧ B) = P(A) P(B)`.

## 3.2 ➕ Inferencia probabilística y teorema de Bayes
`P(H | E) = P(E | H) · P(H) / P(E)`
Ejemplo clásico: prevalencia `P(Enf) = 0,01`; sensibilidad `P(+ | Enf) = 0,9`; falsos positivos `P(+ | ¬Enf) = 0,05`.
`P(+) = 0,9 · 0,01 + 0,05 · 0,99 = 0,0585` → `P(Enf | +) = 0,009 / 0,0585 ≈ 0,154`.
Aunque la prueba sea buena, solo el 15 % de los positivos está enfermo: la **probabilidad a priori** importa.

**Naive Bayes:** supone que las evidencias son independientes dada la clase: `P(C | e₁…eₙ) ∝ P(C) Π P(eᵢ | C)`. Muy usado en filtros de spam.

## 3.3 ➕ Redes bayesianas
**Grafo dirigido acíclico**: cada nodo es una variable aleatoria; cada arco, una influencia directa; cada nodo tiene una **tabla de probabilidad condicional** dados sus padres. La conjunta se factoriza:
`P(X₁, …, Xₙ) = Π P(Xᵢ | Padres(Xᵢ))`.
Ventaja: con n variables binarias la conjunta completa necesita 2ⁿ − 1 números; la red, muchos menos.

**Ejemplo (alarma de Pearl):** Robo → Alarma ← Sismo; Alarma → LlamaJuan; Alarma → LlamaMaría.
`P(R, S, A, J, M) = P(R) P(S) P(A | R, S) P(J | A) P(M | A)`.

## 3.4 ➕ Patrones de inferencia

| Patrón | Dirección | Ejemplo |
|---|---|---|
| Causal (predictivo) | causa → efecto | sabiendo que hubo robo, ¿sonará la alarma? |
| Diagnóstico | efecto → causa | llamó Juan: ¿hubo robo? |
| Intercausal (*explaining away*) | entre causas de un mismo efecto | sonó la alarma y sé que hubo sismo: baja la probabilidad de robo |
| Mixto | combinación | |

## 3.5 ➕ Evidencia con incertidumbre
Cuando la observación misma es dudosa («creo al 80 % que oí la alarma»): **evidencia virtual** o regla de **Jeffrey**, que actualiza con la nueva distribución sobre la variable observada en vez de fijarla.

## 3.6 ➕ Separación-d
Criterio gráfico para saber si dos variables son **independientes dada la evidencia** E. Un camino está **bloqueado** si contiene:

| Estructura | Bloqueado cuando |
|---|---|
| Cadena `A → B → C` | B **está** en E |
| Bifurcación `A ← B → C` | B **está** en E |
| Colisionador `A → B ← C` | **ni B ni sus descendientes** están en E |

Si todos los caminos entre X e Y están bloqueados, X e Y son **d-separadas** (independientes dado E).
Ejemplo: Robo y Sismo son independientes sin evidencia (colisionador en Alarma); al observar Alarma o una llamada, dejan de serlo.

## 3.7 ➕ Aplicaciones reales
La fuente solo nombra el tema («práctica en aplicaciones reales»). Todo lo que sigue es ampliación propia.

### Dominios y casos conocidos ➕

| Dominio | Qué se modela | Casos o ejemplos |
|---|---|---|
| Diagnóstico médico | enfermedades (causas) → síntomas y resultados de pruebas (efectos) | Pathfinder (patología de ganglios linfáticos), QMR-DT (medicina interna, cientos de enfermedades y miles de hallazgos) |
| Filtros de spam | clase {spam, no spam} → palabras del mensaje (Naive Bayes, una red con forma de estrella) | filtros bayesianos de correo, módulo bayesiano de SpamAssassin |
| Detección de fallas y soporte técnico | componentes defectuosos → síntomas observables | asistentes de solución de problemas de impresoras en Windows; diagnóstico de autos, redes y equipos industriales |
| Monitoreo de sistemas críticos | estado oculto del sistema → lecturas de sensores | sistema Vista (NASA) para la propulsión del transbordador espacial; monitoreo de plantas eléctricas |
| Finanzas y riesgo | factores del cliente o del mercado → impago o fraude | *scoring* de crédito, detección de fraude con tarjetas, riesgo operativo |
| Robótica y seguimiento | posición oculta en el tiempo → mediciones ruidosas | **redes bayesianas dinámicas**: filtros de Kalman y de partículas para localización (SLAM) |
| Voz y bioinformática | estados ocultos → señales observadas | modelos ocultos de Markov (un caso particular de red dinámica); redes de regulación genética |
| Prueba forense y jurídica | hipótesis (culpable o inocente) → evidencias (ADN, testigos) | evaluar la fuerza de la evidencia y evitar la «falacia del fiscal» (confundir `P(E | H)` con `P(H | E)`) |
| Ecología y medio ambiente | clima, uso del suelo → especies, riesgo de incendio o inundación | apoyo a decisiones de gestión ambiental |

**Por qué encajan bien:** combinan el conocimiento experto (la estructura causal) con datos (las tablas de probabilidad), razonan en ambas direcciones (de causa a efecto y de efecto a causa), aceptan evidencia parcial (no hace falta observar todo) y son **interpretables**: se puede explicar qué evidencia movió la conclusión.

### Cómo se construye una red en la práctica ➕
1. **Elegir variables y sus valores** (binarias, categóricas o discretizadas). Separar variables de **consulta**, de **evidencia** y **ocultas**.
2. **Definir la estructura**, de preferencia en sentido causal (causa → efecto). Así salen menos arcos y tablas más fáciles de estimar.
3. **Llenar las tablas de probabilidad condicional** con datos, con expertos o con ambas cosas.
4. **Validar**: comprobar las independencias con separación-d, probar casos conocidos, hacer **análisis de sensibilidad** (¿qué tan sensible es la conclusión a cada número?).
5. **Consultar y mantener**: actualizar la red cuando lleguen datos nuevos.

**Aprendizaje desde datos** (conecta con 4.3 Machine learning):
- *Parámetros* con datos completos: frecuencias relativas (máxima verosimilitud), por ejemplo `P(J = v | A = v) = N(J = v, A = v) / N(A = v)`. Se suele aplicar **suavizado de Laplace** (sumar 1 a cada conteo) para no obtener probabilidades 0. Con datos incompletos: algoritmo **EM**.
- *Estructura*: métodos de puntuación (BIC, BDeu con búsqueda *hill climbing*) o métodos basados en pruebas de independencia (algoritmo PC).

**Algoritmos de inferencia:**

| Tipo | Algoritmo | Comentario |
|---|---|---|
| Exacto | enumeración | suma sobre las variables ocultas; costo exponencial |
| Exacto | eliminación de variables | evita repetir cálculos; es el método usual en redes pequeñas y medianas |
| Exacto | árbol de uniones (*junction tree*) | eficiente para muchas consultas sobre la misma red |
| Aproximado | muestreo por rechazo, ponderación por verosimilitud | simples; el primero desperdicia muchas muestras si la evidencia es rara |
| Aproximado | Gibbs (MCMC) | útil en redes grandes |

La inferencia exacta en redes generales es NP-difícil, por eso en redes grandes se usan métodos aproximados.

### Ejemplo resuelto: diagnóstico de fallas en un auto ➕
Red: `BateríaBaja → NoArranca ← SinCombustible`.
Datos: `P(B) = 0,1`; `P(C) = 0,05`; `P(N | B, C) = 0,99`; `P(N | B, ¬C) = 0,9`; `P(N | ¬B, C) = 0,95`; `P(N | ¬B, ¬C) = 0,02`.

1. **Probabilidad de que no arranque** (probabilidad total):
   `P(N) = 0,1·0,05·0,99 + 0,1·0,95·0,9 + 0,9·0,05·0,95 + 0,9·0,95·0,02`
   `= 0,00495 + 0,0855 + 0,04275 + 0,0171 = 0,1503`.
2. **Diagnóstico** (el auto no arranca: ¿es la batería?):
   `P(B | N) = (0,00495 + 0,0855) / 0,1503 ≈ 0,60`. Pasa del 10 % al 60 %.
3. **Explaining away** (además se descubre que no hay combustible):
   `P(B | N, C) = 0,1·0,99 / (0,1·0,99 + 0,9·0,95) = 0,099 / 0,954 ≈ 0,10`.
   La falta de combustible ya *explica* la falla y la sospecha sobre la batería vuelve casi al valor a priori. Ese es el patrón intercausal de 3.4 y el efecto del colisionador de 3.6.

### Decisiones con riesgo ➕
Una red da probabilidades. Para **decidir** se agrega la **utilidad**: se elige la acción con mayor **utilidad esperada** `UE(a) = Σ P(resultado | a, evidencia) · U(resultado)`. Una red extendida con nodos de decisión y de utilidad se llama **diagrama de influencia**.
Ejemplo: con `P(B | N) ≈ 0,60`, conviene más revisar primero la batería (prueba barata y causa más probable) que llamar a la grúa. Si `P(B | N, C) ≈ 0,10`, lo racional es cargar combustible.

### Ejemplo con pgmpy (red de la alarma) ➕
```python
from pgmpy.models import DiscreteBayesianNetwork  # en versiones antiguas: BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

red = DiscreteBayesianNetwork([("Robo", "Alarma"), ("Sismo", "Alarma"),
                               ("Alarma", "Juan"), ("Alarma", "Maria")])

# Estado 0 = falso, 1 = verdadero
cpd_r = TabularCPD("Robo", 2, [[0.999], [0.001]])
cpd_s = TabularCPD("Sismo", 2, [[0.998], [0.002]])
cpd_a = TabularCPD("Alarma", 2,
                   [[0.999, 0.71, 0.06, 0.05],   # Alarma = 0
                    [0.001, 0.29, 0.94, 0.95]],  # Alarma = 1
                   evidence=["Robo", "Sismo"], evidence_card=[2, 2])
cpd_j = TabularCPD("Juan", 2, [[0.95, 0.10], [0.05, 0.90]],
                   evidence=["Alarma"], evidence_card=[2])
cpd_m = TabularCPD("Maria", 2, [[0.99, 0.30], [0.01, 0.70]],
                   evidence=["Alarma"], evidence_card=[2])

red.add_cpds(cpd_r, cpd_s, cpd_a, cpd_j, cpd_m)
assert red.check_model()

inf = VariableElimination(red)
print(inf.query(["Robo"], evidence={"Juan": 1, "Maria": 1}))
# P(Robo = 1 | Juan, María) ≈ 0,284
```
Las columnas de `cpd_a` siguen el orden (Robo, Sismo) = (0,0), (0,1), (1,0), (1,1): el último padre cambia más rápido.
Aunque llamen los dos vecinos, la probabilidad de robo es solo del 28 %, porque el robo es muy raro a priori. Es la misma lección que el ejemplo médico de 3.2.

### Herramientas ➕

| Herramienta | Tipo | Uso típico |
|---|---|---|
| **pgmpy** | biblioteca de Python | construir, aprender e inferir; buena para el proyecto |
| **bnlearn** | paquete de R | aprendizaje de estructura |
| **GeNIe / SMILE** | interfaz gráfica / biblioteca | modelado visual, diagramas de influencia |
| **Netica**, **Hugin** | comerciales | uso profesional e industrial |
| PyMC, Stan | programación probabilística | modelos continuos y bayesianos generales |

### Limitaciones frecuentes ➕
- Las tablas crecen exponencialmente con el número de padres: con k padres binarios hacen falta `2ᵏ` filas. Soluciones: *noisy-OR*, agregar variables intermedias.
- Obtener números confiables de los expertos es difícil, y aparecen sesgos.
- El grafo debe ser acíclico. Para la retroalimentación en el tiempo se usan redes dinámicas.
- Que haya un arco no prueba causalidad si la estructura se aprendió solo de datos.
- Naive Bayes funciona bien en la práctica aunque la independencia sea falsa, pero sus probabilidades suelen estar mal calibradas.

### Conexiones ➕
- Con **2.4 Sistemas expertos**: las redes bayesianas reemplazan los factores de certeza ad hoc por probabilidades coherentes.
- Con **4.3 Machine learning**: Naive Bayes y el aprendizaje de parámetros y de estructura son técnicas de ML.
- Con **4.7 Robótica**: localización y filtrado probabilístico.
- Con el proyecto del segundo parcial («aplicar el proyecto al mundo real», [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial#Contenido]]): una red pequeña de diagnóstico hecha en pgmpy es un candidato viable.

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
