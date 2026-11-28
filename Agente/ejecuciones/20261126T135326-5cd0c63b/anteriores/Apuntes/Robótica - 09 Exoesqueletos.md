---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261126T094809-92d901f1
fuentes: ["Humano/Materias/Robótica/Exoesqueletos.md"]
tags: [dos-cerebros, ia, apunte, robotica]
---
# Robótica · 09 Exoesqueletos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - Práctica|Práctica]] · [[Humano/Estudio/robotica/Simulacros/Robótica - Simulacro|Simulacro]] · [[Humano/Estudio/robotica/Soluciones/Robótica - Soluciones|Soluciones]]

## Qué son e importancia
Estructuras **externas** que se colocan sobre el cuerpo para **asistir, proteger o amplificar** el movimiento. Están transformando la rehabilitación médica, la asistencia a personas con discapacidad motora, la productividad industrial y la capacidad física militar.

## Clasificación
**Por aplicación:**
- **Médicos:** rehabilitación de pacientes con problemas neurológicos o musculares (tras un accidente cerebrovascular, lesión medular, enfermedades neurodegenerativas) y asistencia a la movilidad.
- **Industriales:** reducen fatiga y lesiones al levantar cargas o hacer tareas repetitivas; corrigen la postura y descargan columna y articulaciones.
- **Militares:** aumentan fuerza y resistencia para cargar equipo pesado y moverse en entornos extremos.

**Por estructura:**
| | Pasivos | Activos |
|---|---|---|
| Energía | sin motores: muelles, contrapesos, estructura | actuadores eléctricos o hidráulicos |
| Función | soportan y redistribuyen el peso | amplifican el movimiento |
| Peso y costo | ligeros y baratos | más pesados, complejos y caros |
| Ejemplo ➕ | soporte de hombros para trabajar con brazos en alto | exoesqueleto de piernas para caminar tras una lesión medular |

## Componentes
- **Estructura mecánica:** esqueleto externo ajustado a extremidades o tronco; aluminio, **titanio**, **fibra de carbono**, polímeros avanzados.
- **Actuadores:** motores eléctricos (precisos), hidráulicos (mucha fuerza), neumáticos o músculos artificiales.
- **Sensores:** de **posición** de las articulaciones, de **fuerza** (cuánto empuja el usuario), inerciales.
- **Controladores:** microprocesadores que interpretan los sensores en tiempo real y mandan a los actuadores.

## Control y retroalimentación
- **Algoritmos:** **PID** (corrige el error entre movimiento deseado y real), **adaptativo** (ajusta parámetros a cada usuario o terreno), basado en **aprendizaje automático** (predice la intención de movimiento).
- **Interfaces de mando:** manuales (botones, muletas con mandos), **electromiografía (EMG)**: sensores en la piel detectan la actividad eléctrica de los músculos antes del movimiento; **interfaces cerebro-computadora** (EEG) para usuarios sin control muscular.
- **Retroalimentación háptica:** vibraciones o presión que avisan al usuario (sobrecarga de una articulación, pérdida de equilibrio).

## Diseño y materiales
Selección por resistencia, peso y biocompatibilidad: titanio (alta relación resistencia/peso), aluminio (barato y ligero), fibra de carbono y vidrio (compuestos), polímeros. **Ergonomía:** ajuste personalizado a distintos tamaños, puntos de contacto cómodos, alineación con las articulaciones humanas.

## Desafíos
- **Energía:** baterías que duren una jornada.
- **Peso y volumen:** que no cansen más de lo que ayudan.
- **Seguridad y fiabilidad:** un fallo puede causar una caída; necesitan certificación (➕ como dispositivo médico, por ejemplo aprobación FDA; normas ISO 13482 para robots de cuidado personal).
- **Costo:** los médicos activos pueden costar decenas de miles de dólares; los pasivos industriales, mucho menos.

## Impacto y futuro
Inclusión social de personas con discapacidad, prevención de lesiones laborales y crecimiento del mercado. Tendencias: integración con **IA**, materiales más ligeros, **exotrajes blandos** (*soft exosuits*) de tela con cables, asistencia personalizada.
➕ Ejemplos comerciales: ReWalk y Ekso (médicos), HAL de Cyberdyne (usa señales bioeléctricas), exoesqueletos pasivos de hombro en líneas de montaje automotriz.

## Fuentes originales

- [[Humano/Materias/Robótica/Exoesqueletos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
