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
# Inteligencia Artificial 2 · 05 Razonamiento probabilístico y redes bayesianas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones|Soluciones]]

> [!note] Unidad 3 del temario (3.1–3.7). La fuente escribe «interferencia» probabilística; el término es **inferencia**. Desarrollo ampliado ➕.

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
Diagnóstico médico, filtros de spam, detección de fallas, decisiones con riesgo. Herramientas: **pgmpy** (Python), Netica, GeNIe.

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
