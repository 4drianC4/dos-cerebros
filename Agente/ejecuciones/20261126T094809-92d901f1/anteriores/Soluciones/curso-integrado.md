---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: soluciones
ejecucion: 20261120T181713-1abc41fc
fuentes: ["Humano/Materias/Robótica/Capítulo 1.md", "Humano/Materias/Robótica/Capítulo 2.md", "Humano/Materias/Robótica/DRONES.md", "Humano/Materias/Robótica/Exoesqueletos.md", "Humano/Materias/Robótica/Nanorobótica.md", "Humano/Materias/Robótica/Robots militares.md"]
tags: [dos-cerebros, ia, soluciones]
---
# Robótica: soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/robotica/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/robotica/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/robotica/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/robotica/Simulacros/curso-integrado|Simulacros]]

### Solución P1
Russell y Norvig: agente artificial activo en el mundo físico (enfoque de agentes). Sucar: máquina programable que percibe y actúa con cierta autonomía (añade programabilidad y autonomía).

### Solución P2
ISO añade «varios grados de libertad». IFR exige tres o más ejes.

### Solución P3
(1) No dañar a un humano ni permitir que sufra daño por inacción. (2) Obedecer órdenes salvo conflicto con la 1.ª. (3) Proteger su existencia salvo conflicto con 1.ª y 2.ª.

### Solución P4
Fueron los primeros manipuladores maestro-esclavo (Goertz, 1948) y aportaron la mecánica y el servocontrol que luego se automatizaron.

### Solución P5
1.ª repite secuencias sin percibir; 2.ª percibe información limitada y adapta movimientos; 3.ª se programa en lenguaje natural y planifica tareas.

### Solución P6
Coordenada independiente necesaria para describir el estado del mecanismo; 6 (3 traslaciones + 3 rotaciones).

### Solución P7
(a) neumático: dos posiciones, sencillo y barato. (b) hidráulico: grandes fuerzas. (c) eléctrico (paso a paso o CC con encoder): precisión y control.

### Solución P8
Internos: encoder, tacómetro. Externos: proximidad, táctil, fuerza en muñeca (externo según la fuente: interacción con objetos).

### Solución P9
360°/2000 = 0,18° por pulso.

### Solución P10
Pasivo: sin motores; soporte mecánico y distribución de peso; ligero y barato. Activo: actuadores eléctricos/hidráulicos que amplifican el movimiento; complejo y caro.

### Solución P11
Rastreo/guiado, fuente de energía, capacidad de desplazamiento.

### Solución P12
ESC: regula velocidad (y sentido) de cada motor según la controladora. Gimbal: estabiliza la cámara frente a vibraciones.

### Solución S1
Manipulador: mecanismo de elementos en serie articulados para asir y desplazar objetos, multifuncional, gobernable por operador. Robot: manipulador automático servocontrolado, reprogramable, polivalente, que posiciona y orienta piezas según trayectorias programables; forma de brazo con muñeca.

### Solución S2
IFR: secuencial, trayectoria controlable, adaptativo, telemanipulado. Generaciones 1.ª a 5.ª según percepción, programación y uso de IA (ver apunte).

### Solución S3
6 GDL: 3 para posicionar la punta y 3 para orientar la antorcha. Configuración antropomórfica RRR + muñeca de 3 rotaciones; actuadores eléctricos (servomotores) por precisión.

### Solución S4
Rango (0,2–4 m), precisión (±1 cm), sensibilidad (cambio de salida por cm), resolución (1 mm mínimo detectable), rapidez (20 ms), repetibilidad (±2 mm al repetir). Valores ilustrativos.

### Solución S5
Pinzas toman la pieza (ventosa, pinza mecánica). Herramientas realizan operaciones (soldadura, atornillador).

### Solución S6
Ej. exoesqueletos: estructura externa que asiste el movimiento; componentes: estructura, actuadores, sensores, controlador; aplicaciones: rehabilitación, industria; desafío: costo y acceso equitativo / seguridad del usuario.

**Rúbrica:** definición precisa 40 %, justificación técnica 40 %, ejemplos 20 %.

## Fuentes registradas

- [[Humano/Materias/Robótica/Capítulo 1]]
- [[Humano/Materias/Robótica/Capítulo 2]]
- [[Humano/Materias/Robótica/DRONES]]
- [[Humano/Materias/Robótica/Exoesqueletos]]
- [[Humano/Materias/Robótica/Nanorobótica]]
- [[Humano/Materias/Robótica/Robots militares]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
