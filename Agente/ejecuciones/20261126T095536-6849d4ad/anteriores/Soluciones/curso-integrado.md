---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: soluciones
ejecucion: 20261120T181712-dfbe4367
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, soluciones]
---
# Inteligencia Artificial 2: soluciones explicadas

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/ia2/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/ia2/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/ia2/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/ia2/Simulacros/curso-integrado|Simulacros]]

Abrir solo después de intentar. Las soluciones se basan en conocimiento general (Propuesta de IA pendiente de contrastar), salvo la definición de clase.

## Práctica

### Solución P1
Clase: campo de las ciencias de la computación cuya meta es que una computadora razone de manera similar a un humano. Otro enfoque: **actuar racionalmente** (agente que elige la acción que maximiza su desempeño esperado), sin exigir imitar al humano.

### Solución P2
Memorístico: guarda resultados y los recupera tal cual; no generaliza a casos nuevos. Inductivo: a partir de ejemplos construye una regla general que se aplica a casos no vistos, con riesgo de error.

### Solución P3
Cláusula con a lo sumo un literal positivo, p. ej. `¬A ∨ ¬B ∨ C`, equivalente a `A ∧ B → C`. Permite inferencia eficiente (Prolog).

### Solución P4
EBL usa una teoría del dominio para explicar por qué el ejemplo pertenece al concepto; generaliza la explicación (no el ejemplo). La inducción carece de esa teoría y necesita muchos ejemplos para distinguir rasgos relevantes de casuales.

### Solución P5
Base de conocimiento (reglas), memoria de trabajo (hechos), motor de inferencia (selecciona y dispara reglas), módulo de explicación (justifica conclusiones), interfaz de usuario y, opcionalmente, módulo de adquisición de conocimiento.

### Solución P6
Adelante: hechos {lluvia} → R1 dispara → {lluvia, suelo_mojado} → R3 → {…, resbaloso}. R2 no dispara (no hay aspersor). Atrás: meta resbaloso ← R3 requiere suelo_mojado ← R1 requiere lluvia (hecho) ✓.

### Solución P7
`P(+) = 0,9·0,01 + 0,05·0,99 = 0,009 + 0,0495 = 0,0585`. `P(E|+) = 0,009 / 0,0585 ≈ 0,154`. Pese a la prueba positiva, solo ~15 % por la baja prevalencia.

### Solución P8
Sin observar Césped: independientes (colisionador bloquea). Observando Césped: quedan dependientes; saber que llovió reduce la probabilidad del aspersor (*explaining away*).

### Solución P9
Cromosoma binario de 5 bits; aptitud `f(x)=x²`; selección por ruleta o torneo; cruce de un punto; mutación por inversión de bit con baja probabilidad; repetir generaciones hasta converger en `11111` (31).

**Rúbrica práctica:** definición correcta 40 %, ejemplo pertinente 30 %, procedimiento mostrado 30 %.

## Simulacro

### Solución S1
Un programa aprende de E respecto a T y P si su desempeño en T, medido por P, mejora con E. Ej.: T = clasificar correos, P = % acertado, E = correos etiquetados.

### Solución S2
Consejos: un experto da una instrucción de alto nivel que se operacionaliza. Analogía: se transfiere la solución de un problema conocido a uno similar. Descubrimiento: el sistema busca regularidades sin que se le indique el concepto objetivo.

### Solución S3
Estudia cuántos ejemplos y cuánto cómputo hacen falta para que, con probabilidad al menos 1−δ, la hipótesis aprendida tenga error menor que ε. Relaciona tamaño del espacio de hipótesis con número de ejemplos.

### Solución S4
Inicio {fiebre, dolor_garganta}. R3 → tos. R1 (fiebre ∧ tos) → gripe. R2 → reposo. Final {fiebre, dolor_garganta, tos, gripe, reposo}.

### Solución S5
Llamada aumenta la creencia en Alarma y, por tanto, en Robo (diagnóstica). Al saber Sismo, la Alarma queda explicada y la probabilidad de Robo baja: *explaining away* (intercausal).

### Solución S6
(a) Árbol de decisión con historial etiquetado; desventaja: requiere muchos datos. (b) Reglas de un experto en ventas; desventaja: costoso de mantener y no aprende solo. (c) Red neuronal con muchos datos; desventaja: poca explicabilidad.

**Rúbrica simulacro:** A 30, B 40 (secuencia correcta 60 %, justificación 40 %), C 30 (10 por enfoque).

## Fuentes registradas

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
