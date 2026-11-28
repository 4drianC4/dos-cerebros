---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto.md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 05 Pruebas de caja negra

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 05 Pruebas de caja negra - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 05 Pruebas de caja negra - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 05 Pruebas de caja negra - Soluciones|Soluciones]]

## Caja negra
Se diseñan los casos **a partir de la especificación**, sin mirar el código: se prueban entradas y se comparan salidas. Un **caso de prueba** tiene: **entrada**, **salida esperada** y **salida real**; ambas salidas se comparan para validar.

Técnicas: **particiones de equivalencia**, **análisis de valores límite (BVA)**, **grafos causa-efecto / tablas de decisión**, **pruebas por intuición** (adivinación de errores) y **pruebas de usabilidad** (tema 06).

## Particiones (clases) de equivalencia
Dividir las entradas en grupos que el sistema debería tratar igual; basta **un caso por clase**. Reglas de clase:
1. **Rango de valores** — «edad entre 18 y 60»: 1 clase válida (18 ≤ edad ≤ 60) y 2 no válidas (< 18 y > 60).
2. **Conjunto de valores** — peaje: moto 3 Bs, auto 5 Bs, camión 10 Bs: **una clase válida por valor** (cada uno tiene comportamiento distinto) y una no válida (otro vehículo).
3. **Condición lógica** — «apellido de casada, puede estar en blanco»: válida en blanco, válida con letras, no válida con números u otros símbolos.

> [!note] El apunte escribe «particiones por equipo»: es **por equivalencia**.

## Análisis de valores límite (BVA) ➕
Los errores se concentran en los bordes (`<` en vez de `<=`). Para un rango [a, b] se prueban `a−1, a, a+1, b−1, b, b+1`.
Edad 18–60 → **17, 18, 19, 59, 60, 61**.

## Ejemplo completo ➕
Requisito: «descuento del 10 % para compras de 100 a 500 Bs; fuera de ese rango, sin descuento; montos negativos son inválidos».

| Clase | Representante | Esperado |
|---|---|---|
| inválida (< 0) | −5 | error |
| sin descuento (0–99,99) | 50 | sin descuento |
| con descuento (100–500) | 300 | 10 % |
| sin descuento (> 500) | 800 | sin descuento |
Límites: −0,01, 0, 99,99, 100, 500, 500,01.

## Tablas de decisión y grafos causa-efecto ➕
(La nota «Causa y Efecto» solo tiene la fecha.) Para reglas que combinan condiciones. Se listan **causas** (condiciones) y **efectos** (acciones) y se arma una tabla con cada combinación.
Ejemplo: «se aprueba un crédito si el cliente tiene ingresos suficientes **y** no tiene deudas, o si tiene un garante».

| Regla | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Ingresos suficientes | S | S | N | N |
| Sin deudas | S | N | – | – |
| Tiene garante | – | N | S | N |
| **Aprobar** | ✔ | ✘ | ✔ | ✘ |
Cada columna es un caso de prueba. El grafo causa-efecto representa las mismas relaciones lógicas (Y, O, NO) antes de derivar la tabla.

## Pruebas por intuición
El tester usa su experiencia para atacar puntos débiles típicos: campos vacíos, cero, valores negativos, textos muy largos, caracteres especiales, fechas imposibles (30 de febrero), doble clic en «pagar».

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
