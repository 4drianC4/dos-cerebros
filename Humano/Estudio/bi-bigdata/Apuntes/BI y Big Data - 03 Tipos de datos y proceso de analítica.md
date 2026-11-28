---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.5. Tipos de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.6. Proceso de analítica.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 03 Tipos de datos y proceso de analítica

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 03 Tipos de datos y proceso de analítica - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 03 Tipos de datos y proceso de analítica - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 03 Tipos de datos y proceso de analítica - Soluciones|Soluciones]]

## Tipos de datos

| Tipo | Descripción | Ejemplos | Análisis |
|---|---|---|---|
| **Estructurados** | formato predefinido (filas y columnas) | tablas SQL, hojas de cálculo | fácil |
| **No estructurados** | sin formato predefinido | texto libre, correos, imágenes, audio, video | difícil pero muy valioso |
| **Semiestructurados** | cierta organización con partes libres | JSON, XML, registros (logs), correos con cabeceras | requiere enfoque flexible |

➕ Se estima que la mayor parte de los datos de una organización (cerca del 80 %) es no estructurada: por eso el BI tradicional, centrado en tablas, se complementa con Big Data.

➕ Ejemplo de dato semiestructurado:
```json
{"cliente": "Ana", "compras": [{"producto": "té", "monto": 25}], "comentario": "llegó tarde"}
```
Tiene estructura (campos) y una parte libre (el comentario).

## ➕ Escalas de medición
Útiles para saber qué cálculo es válido: **nominal** (categorías: ciudad), **ordinal** (orden: satisfacción baja/media/alta), **intervalo** (temperatura) y **razón** (ventas, edad: con cero real).

## Proceso de analítica
1. **Recopilación:** extraer datos de diversas fuentes.
2. **Análisis:** aplicar estadística o minería de datos para explorar y comprender.
3. **Interpretación:** dar sentido a los resultados tras analizarlos y visualizarlos.
4. **Toma de decisiones:** usar lo obtenido en estrategias de negocio.

## ➕ Cuatro niveles de analítica

| Nivel | Pregunta | Ejemplo |
|---|---|---|
| Descriptiva | ¿qué pasó? | ventas del trimestre por región |
| Diagnóstica | ¿por qué pasó? | las ventas bajaron por quiebre de stock |
| Predictiva | ¿qué pasará? | demanda estimada para diciembre |
| Prescriptiva | ¿qué debo hacer? | cuánto reponer y dónde |

El BI clásico cubre sobre todo descriptiva y diagnóstica; la minería de datos y el machine learning añaden predictiva y prescriptiva.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.5. Tipos de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.6. Proceso de analítica]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
