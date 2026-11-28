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
# Inteligencia Artificial 2 · 06 Machine learning, deep learning y áreas aplicadas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Soluciones|Soluciones]]

> [!note] Unidad 4 del temario (4.1, 4.3–4.8). Desarrollo ampliado ➕.

## 4.3 ➕ Machine learning
Flujo de un proyecto: definir el problema → recolectar y limpiar datos → separar **entrenamiento / validación / prueba** → elegir modelo → entrenar → evaluar → desplegar y monitorear.

| Tarea | Algoritmos |
|---|---|
| Clasificación | regresión logística, árboles de decisión, random forest, SVM, k-NN, Naive Bayes |
| Regresión | regresión lineal, árboles, gradient boosting |
| Agrupamiento | k-means, DBSCAN, jerárquico |
| Reducción de dimensión | PCA, t-SNE |

**Métricas de clasificación:** matriz de confusión; `precisión = VP/(VP+FP)`, `exhaustividad (recall) = VP/(VP+FN)`, `exactitud = (VP+VN)/total`, F1 = media armónica de precisión y recall.
Ejemplo: VP = 40, FP = 10, FN = 20 → precisión 0,8; recall 0,67; F1 ≈ 0,73.
**Sobreajuste** (memoriza el entrenamiento) frente a **subajuste** (modelo demasiado simple); se diagnostica comparando el error de entrenamiento y de validación.

## 4.4 ➕ Deep learning
Redes neuronales con **muchas capas** que aprenden representaciones automáticamente.
- **CNN (convolucionales):** imágenes; filtros que detectan bordes, texturas, objetos.
- **RNN / LSTM:** secuencias (texto, series temporales).
- **Transformers:** mecanismo de **atención**; base de los modelos de lenguaje grandes (GPT, Claude, BERT).
- **Generativos:** GAN, modelos de difusión (imágenes), modelos de lenguaje.
Requieren muchos datos y GPU.

## 4.5 ➕ Visión artificial
Clasificación de imágenes, detección de objetos (YOLO), segmentación, reconocimiento facial, OCR. Aplicaciones: control de calidad, vehículos autónomos, diagnóstico médico por imagen.

## 4.6 ➕ Procesamiento de lenguaje natural
Tokenización, vectores, embeddings, modelos de lenguaje; traducción, chatbots, análisis de sentimiento. Ver [[Humano/Estudio/npl/PLN - Mapa de estudio|PLN]] en esta bóveda.

## 4.7 ➕ Robótica
Percepción, planificación y control de robots; aprendizaje por refuerzo para locomoción y manipulación. Ver la materia de Robótica.

## 4.8 ➕ Herramientas y lenguajes

| Herramienta | Uso |
|---|---|
| Python | lenguaje dominante |
| NumPy, pandas | datos |
| scikit-learn | ML clásico |
| TensorFlow / Keras, PyTorch | deep learning |
| Prolog, CLIPS | lógica y sistemas expertos |
| Jupyter, Google Colab | experimentación |
| Hugging Face | modelos preentrenados |

## ➕ Ética y riesgos
Sesgos en los datos que producen decisiones injustas, privacidad, explicabilidad («caja negra»), desinformación, impacto en el empleo. Principios: transparencia, equidad, responsabilidad, supervisión humana.

## ➕ Idea para el proyecto del curso
El curso pide aplicar un proyecto al mundo real: por ejemplo, un clasificador de enfermedades de cultivos con fotos (CNN con transferencia de aprendizaje) o un sistema experto de orientación de trámites universitarios.

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
