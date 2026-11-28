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
# Inteligencia Artificial 2 · 04 Razonamiento con reglas y sistemas expertos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones|Soluciones]]

> [!note] Unidad 2 del temario (2.1–2.5). El examen pide **sistemas expertos, capítulos 18 y 21** del libro de referencia. Desarrollo ampliado ➕.

## 2.1 ➕ El enfrentamiento con el mundo
Un agente necesita **representar** lo que sabe del mundo y **razonar** para decidir. Representaciones: lógica proposicional y de predicados, reglas, marcos, redes semánticas, ontologías.

## 2.2 ➕ Razonamiento con cláusulas de Horn
Una **cláusula de Horn** tiene a lo sumo un literal positivo: `¬A ∨ ¬B ∨ C`, equivalente a la regla `A ∧ B → C`. Los **hechos** son cláusulas con un solo literal positivo (`A`). Permiten inferencia en tiempo **lineal** (base de Prolog).

**Encadenamiento hacia adelante** (dirigido por datos): desde los hechos, disparar reglas cuyas condiciones se cumplen, agregando conclusiones hasta no poder más (o alcanzar la meta).
**Encadenamiento hacia atrás** (dirigido por metas): desde la meta, buscar reglas que la concluyan y convertir sus condiciones en submetas, hasta llegar a hechos.

Ejemplo: reglas `R1: fiebre ∧ tos → gripe`, `R2: gripe → reposo`, `R3: dolor_garganta → tos`; hechos `fiebre, dolor_garganta`.
- Adelante: R3 → tos; R1 → gripe; R2 → reposo.
- Atrás (meta reposo): R2 pide gripe → R1 pide fiebre (hecho ✓) y tos → R3 pide dolor_garganta (hecho ✓).

## 2.3 ➕ Mantenimiento de una base de conocimiento dinámica
Cuando un hecho cambia o se retira, hay que retirar las conclusiones que dependían de él. Los **sistemas de mantenimiento de la verdad** (TMS, JTMS) guardan para cada conclusión sus **justificaciones** para revisarlas. Relacionado con el **razonamiento no monótono** (las conclusiones pueden retractarse ante nueva información: «los pájaros vuelan» hasta saber que es un pingüino).

## 2.4 ➕ Sistemas expertos
Programas que emulan el razonamiento de un **experto humano** en un dominio acotado.

| Componente | Función |
|---|---|
| **Base de conocimiento** | reglas SI–ENTONCES del dominio |
| **Base de hechos (memoria de trabajo)** | datos del caso actual |
| **Motor de inferencia** | elige y dispara reglas (adelante o atrás); resuelve conflictos cuando varias aplican |
| **Módulo de explicación** | responde «¿por qué?» y «¿cómo llegaste a eso?» |
| **Interfaz de usuario** | diálogo con el usuario |
| **Módulo de adquisición** | ayuda al ingeniero del conocimiento a cargar reglas |

**Ejemplos históricos:** **MYCIN** (infecciones de la sangre; usaba **factores de certeza**), **DENDRAL** (estructura química), **XCON/R1** (configuración de computadoras DEC), **PROSPECTOR** (geología).
**Roles:** experto del dominio, **ingeniero del conocimiento** (extrae y formaliza el saber), usuario final.
**Ventajas:** disponibilidad permanente, consistencia, explicación. **Limitaciones:** el **cuello de botella de la adquisición** del conocimiento, fragilidad fuera del dominio, mantenimiento costoso.
**Herramientas:** CLIPS, Jess, Drools, Prolog.

➕ Ejemplo de regla en CLIPS:
```clips
(defrule recomendar-reposo
   (sintoma fiebre) (sintoma tos)
   =>
   (assert (diagnostico gripe))
   (printout t "Se recomienda reposo" crlf))
```

## 2.5 ➕ Aprendizaje de reglas
Inducir reglas a partir de datos en vez de pedirlas a un experto.
**Cobertura secuencial** (algoritmos como CN2, RIPPER): aprender una regla que cubra muchos ejemplos positivos y ningún negativo, quitar los cubiertos y repetir.
Ejemplo de resultado: `SI ingresos = altos ∧ deudas = no ENTONCES crédito = aprobar`.
Para cálculo proposicional (2.5.1), las condiciones son conjunciones de atributos con valores. (El punto 2.5.2 está vacío en la fuente.)

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
