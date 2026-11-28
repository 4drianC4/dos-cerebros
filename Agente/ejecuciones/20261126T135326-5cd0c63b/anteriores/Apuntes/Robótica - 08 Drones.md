---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261126T094809-92d901f1
fuentes: ["Humano/Materias/Robótica/DRONES.md"]
tags: [dos-cerebros, ia, apunte, robotica]
---
# Robótica · 08 Drones

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - Práctica|Práctica]] · [[Humano/Estudio/robotica/Simulacros/Robótica - Simulacro|Simulacro]] · [[Humano/Estudio/robotica/Soluciones/Robótica - Soluciones|Soluciones]]

## Qué es un dron
Aeronave **sin tripulación** que no transporta personas y se maneja **a distancia** o de forma autónoma. Términos: **VANT** (vehículo aéreo no tripulado), **UAV** (*unmanned aerial vehicle*), **UAS** (el sistema completo: aeronave + estación + enlace), **RPAS** (*remotely piloted aircraft system*).

## Historia
La idea es antigua; se suelen citar los blancos aéreos y aviones teledirigidos de las guerras mundiales y Vietnam, y la popularización civil con Jordi Muñoz (3D Robotics, ~2009). A **Abraham Karem** (ingeniero israelí-estadounidense) se le atribuye el dron militar moderno de larga autonomía (➕ antecesor del Predator).

> [!warning] Corrección
> El documento escribe «Abraham E. Karen»; el nombre es **Karem**.

## Partes
| Parte | Función |
|---|---|
| **Chasis o marco** | une y sostiene todo; ligero y rígido (fibra de carbono, plástico) |
| **Brazos** | sostienen los motores; largos = estabilidad, cortos = maniobrabilidad |
| **Motores** | sin escobillas (*brushless*) en el extremo de cada brazo; generan el empuje |
| **Hélices** | crean sustentación; su paso y diámetro definen empuje y eficiencia |
| **Batería** | normalmente LiPo; define la autonomía (minutos) |
| **Controladora de vuelo** | el «cerebro»: lee sensores y ajusta los motores |
| **Sensores** | IMU (acelerómetro + giroscopio), magnetómetro (brújula), **barómetro** (altura), **GPS**, sensor de velocidad del aire, sensores de distancia |
| **ESC** (variadores) | regulan velocidad y sentido de cada motor según la controladora |
| **Cámara y gimbal** | la cámara para foto y video; el **gimbal** (cardán) la estabiliza frente a vibraciones |
| **Estación de control** | emisor/receptor de radio, gestión de datos y mando |
| **Tren de aterrizaje** | protege el dron y la cámara al tocar suelo |
| Complementos | carga útil para transporte, luces para espectáculos, rociadores agrícolas |

## Principios de vuelo y control
- **Aerodinámica:** las hélices crean una **diferencia de presión** que genera sustentación.
- ➕ En un **cuadricóptero**, dos hélices giran en sentido horario y dos en antihorario para anular el par. Variando la velocidad relativa:
  - todas más rápido → **sube**;
  - más rápido las de atrás que las de adelante → **cabeceo** hacia adelante (avanza);
  - más rápido las de un lado → **alabeo** (se desplaza lateralmente);
  - más rápido las de un sentido de giro → **guiñada** (rota sobre su eje).
- **PID:** mantiene la estabilidad ajustando continuamente los motores según el error de actitud.
- **SLAM** (*simultaneous localization and mapping*): navegar en lugares desconocidos sin GPS, construyendo el mapa con cámaras y sensores de distancia mientras se ubica en él.
- **IA y aprendizaje automático:** redes neuronales profundas para reconocer obstáculos, personas o vehículos; **aprendizaje por refuerzo** para aprender a navegar por prueba y error con recompensas.
- **Programación:** ➕ PX4 o ArduPilot como firmware, protocolo MAVLink, Python (DroneKit), C++, ROS.

## Aplicaciones
Fotografía y video aéreo, **agricultura de precisión** (salud de cultivos con cámaras multiespectrales, fumigación), inspección de infraestructura, rescate, logística, cartografía.

**En Bolivia:** agricultura de precisión; **minería** y exploración geológica (mapear terrenos e inspeccionar instalaciones); **conservación** (monitoreo del Parque Nacional Madidi y del Kaa-Iya del Gran Chaco, control de incendios y caza furtiva); **seguridad** y vigilancia de zonas de difícil acceso; **mapeo y ordenamiento territorial** en una topografía compleja.

## ➕ Regulación
Volar exige respetar la normativa de aviación civil del país (en Bolivia, la DGAC): registro, altura máxima, distancia a aeropuertos y a personas, y privacidad.

## Fuentes originales

- [[Humano/Materias/Robótica/DRONES]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
