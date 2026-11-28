---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/6.Big Data.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/7. Big Data vs BI.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 08 Big Data - concepto, 5 V y relación con BI

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 08 Big Data - concepto, 5 V y relación con BI - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 08 Big Data - concepto, 5 V y relación con BI - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 08 Big Data - concepto, 5 V y relación con BI - Soluciones|Soluciones]]

## Definición
**Big Data** es el conjunto de tecnologías que permiten **recopilar, almacenar, gestionar, analizar y visualizar**, potencialmente en **tiempo real**, grandes conjuntos de datos **heterogéneos**. También: datos cuyo volumen, diversidad y complejidad **exigen nuevas arquitecturas, técnicas y algoritmos** para extraer valor.

El reto ya no es recopilar datos sino **extraer su valor y convertirlos en conocimiento**.

## Las 5 V

| V | Significado | Ejemplo |
|---|---|---|
| **Volumen** | cantidades enormes (TB, PB) | registros de una red social |
| **Velocidad** | se generan y deben procesarse rápido | sensores, transacciones por segundo |
| **Variedad** | estructurados, semi y no estructurados | tablas, JSON, video |
| **Veracidad** | confiabilidad y calidad | datos ruidosos de redes sociales |
| **Valor** | utilidad para el negocio | recomendaciones que aumentan ventas |

## ¿Por qué Big Data? Escalabilidad
Leer **100 TB** en **un nodo** a 50 MB/s: `100 × 10⁶ MB / 50 MB/s = 2 × 10⁶ s ≈ 23 días`.
Con **1000 nodos** en paralelo: `2000 s ≈ 33 minutos`. Es **divide y vencerás**: repartir datos y cómputo en un **clúster**.

Pilares: **almacenamiento distribuido**, **computación paralela**, **escalabilidad horizontal** (añadir máquinas) y **redundancia** (réplicas ante fallos). Tecnologías: **Hadoop** y **Spark**.

## BI frente a Big Data
Big Data puede verse como una **evolución** de BI.

| | Business Intelligence | Big Data |
|---|---|---|
| Fuentes | estructuradas, internas | también no estructuradas: lenguaje natural, redes sociales, sensores, *wearables* |
| Almacenamiento | servidor central, base relacional | distribuido |
| Procesamiento | por lotes, offline | paralelo masivo, potencialmente en tiempo real |
| Pregunta típica | ¿qué pasó? | ¿qué patrones hay?, ¿qué pasará? |

## Big Data y conceptos vecinos
- **Data warehouse:** almacén para decidir; una solución Big Data es **almacén y además** tecnología de procesamiento, análisis y visualización.
- **Minería de datos:** busca información concreta en partes específicas de los datos; Big Data provee la infraestructura para tratar todo el volumen.
- **Computación en la nube:** paradigma para ofrecer cómputo por internet; Big Data la usa como plataforma.
- **Ciencia de datos:** ámbito que engloba las habilidades del análisis inteligente de datos, incluido Big Data.

## Privacidad y aplicaciones
Proteger la **privacidad y seguridad** es un desafío constante (➕ leyes de protección de datos, anonimización, consentimiento). Aplicaciones: finanzas (fraude), salud (epidemiología), marketing (recomendación), transporte, plataformas multimedia. Su evolución va unida a la **IA** y el aprendizaje automático.

## ➕ Ejemplos reales
- Recomendaciones de series y productos según historiales de millones de usuarios.
- Detección de fraude en tiempo real con cada transacción de tarjeta.
- Mantenimiento predictivo con sensores de máquinas industriales.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/6.Big Data]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/7. Big Data vs BI]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
