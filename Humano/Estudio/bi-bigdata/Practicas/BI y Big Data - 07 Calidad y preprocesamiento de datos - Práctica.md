---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: practica
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.1 La calidad de los datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.2. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.3. Interacción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.4. Técnicas de Reducción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.5. Rutinas de Transformación de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.6. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.7. Métodos de Preprocesamiento de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.8. Redefinición continua.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.9. Avanzando hacia el futuro.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.10. Desafíos futuros.md"]
tags: [dos-cerebros, ia, practica, bi-bigdata]
---
# Business Intelligence y Big Data · 07 Calidad y preprocesamiento de datos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 07 Calidad y preprocesamiento de datos|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Dimensiones de calidad
¿Qué dimensión falla? (a) un cliente con edad 230; (b) el 30 % de los registros sin teléfono; (c) «La Paz», «LPZ» y «La paz» para la misma ciudad; (d) un inventario actualizado hace tres meses.
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Normalización
Ingresos: 2000, 3500, 5000, 8000. Normaliza con min-max a [0, 1] y calcula el z-score de 8000 (desviación poblacional).
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Binning
Precios ordenados: 4, 8, 15, 21, 21, 24, 25, 28, 34. Divide en 3 intervalos de igual frecuencia y suaviza por medias y por límites.
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Faltantes
En una tabla de pacientes faltan el 5 % de las edades y el 40 % del campo «alergias». Propón un tratamiento para cada caso y justifícalo.
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones#Solución P4|Ver solución]]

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
