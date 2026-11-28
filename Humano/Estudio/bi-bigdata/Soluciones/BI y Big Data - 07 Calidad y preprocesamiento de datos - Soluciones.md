---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.1 La calidad de los datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.2. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.3. Interacción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.4. Técnicas de Reducción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.5. Rutinas de Transformación de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.6. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.7. Métodos de Preprocesamiento de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.8. Redefinición continua.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.9. Avanzando hacia el futuro.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.10. Desafíos futuros.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 07 Calidad y preprocesamiento de datos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 07 Calidad y preprocesamiento de datos|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 07 Calidad y preprocesamiento de datos - Práctica|Práctica]]

### Solución P1
a) exactitud (valor imposible) · b) completitud · c) consistencia · d) actualidad.

### Solución P2
Min-max `(x − 2000) / 6000`: **0; 0,25; 0,5; 1**.
Media 4625; desviaciones −2625, −1125, 375, 3375; varianza `19 687 500 / 4 = 4 921 875`; σ ≈ 2218,5. z(8000) = `3375 / 2218,5 ≈ 1,52`.

### Solución P3
Intervalos: [4, 8, 15], [21, 21, 24], [25, 28, 34].
- Por medias: **9, 9, 9 · 22, 22, 22 · 29, 29, 29**.
- Por límites (cada valor pasa al límite más cercano): **4, 4, 15 · 21, 21, 24 · 25, 25, 34**.

### Solución P4
- **Edad (5 %):** imputar con la mediana (o la mediana por grupo, como sexo y servicio); el porcentaje es bajo y la mediana es robusta.
- **Alergias (40 %):** no imputar un valor inventado; crear la categoría «no registrado» y avisar del problema de calidad. Imputar datos clínicos puede ser peligroso.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.1 La calidad de los datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.2. Rutinas de Limpieza de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.3. Interacción de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.4. Técnicas de Reducción de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.5. Rutinas de Transformación de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.6. Rutinas de Limpieza de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.7. Métodos de Preprocesamiento de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.8. Redefinición continua]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.9. Avanzando hacia el futuro]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.10. Desafíos futuros]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
