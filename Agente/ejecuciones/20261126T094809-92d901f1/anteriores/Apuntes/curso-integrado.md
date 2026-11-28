---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261120T181713-1abc41fc
fuentes: ["Humano/Materias/Robótica/Capítulo 1.md", "Humano/Materias/Robótica/Capítulo 2.md", "Humano/Materias/Robótica/DRONES.md", "Humano/Materias/Robótica/Exoesqueletos.md", "Humano/Materias/Robótica/Nanorobótica.md", "Humano/Materias/Robótica/Robots militares.md"]
tags: [dos-cerebros, ia, apunte]
---
# Robótica: apunte integrado

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/robotica/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/robotica/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/robotica/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/robotica/Soluciones/curso-integrado|Soluciones]]

## Alcance y procedencia
Fuentes: [[Humano/Materias/Robótica/Capítulo 1]] (introducción, historia, definiciones y clasificación), [[Humano/Materias/Robótica/Capítulo 2]] (morfología: elementos mecánicos, transmisiones, actuadores, sensores, efectores) y cuatro investigaciones temáticas: [[Humano/Materias/Robótica/DRONES]], [[Humano/Materias/Robótica/Exoesqueletos]], [[Humano/Materias/Robótica/Nanorobótica]] y [[Humano/Materias/Robótica/Robots militares]]. [[Humano/Materias/Robótica/TAREAS]] está vacía. Las investigaciones parecen trabajos de exposición (autoría no verificada); sus cifras y fechas deben contrastarse. Lo marcado **Propuesta de IA pendiente de contrastar** no está en las fuentes.

---

# Capítulo 1. Introducción a la robótica

## 1. Definiciones de robot
| Fuente citada en clase | Definición |
|---|---|
| Instituto de Robótica de América (RIA) | Manipulador programable y multifuncional para mover materiales, partes, herramientas o dispositivos mediante movimientos programados para tareas diversas |
| Russell y Norvig | Agente activo artificial cuyo ambiente es el mundo físico |
| Jones y Flynn | Conexión inteligente de percepción a acción |
| Sucar | Máquina programable capaz de percibir y actuar en el mundo con cierta autonomía |

[[Humano/Materias/Robótica/Capítulo 1#Un robot es...]]

**Definiciones de robot industrial:** RIA (manipulador multifuncional reprogramable … según trayectorias variables), **ISO** (añade «con varios grados de libertad»), **AFNOR** (define primero el *manipulador* —mecanismo de elementos en serie articulados, gobernable por un operador— y luego el *robot* —manipulador automático servocontrolado, reprogramable, polivalente, con forma de brazo terminado en muñeca—) e **IFR** (ISO/TR 8373: máquina de manipulación automática, reprogramable, multifuncional, con **tres o más ejes**). Diferencia cultural: para los japoneses cualquier dispositivo mecánico con articulaciones para manipular ya es robot. [[Humano/Materias/Robótica/Capítulo 1#¿qué es un robot industrial?]]

## 2. Tipos, aplicaciones y áreas
- **Tipos:** manipuladores (brazos), móviles, híbridos (móviles con manipulación), vehículos autónomos, caminantes (2 patas humanoides; 4/6 patas tipo insecto).
- **Tipos de robótica:** industrial (tareas mecánicas repetitivas, eficientes y baratas), de servicio (servicios a la sociedad), inteligente (razonamiento), humanoide (imita habilidades humanas).
- **Aplicaciones:** manufactura, ambientes hostiles, exploración espacial, servicio, telepresencia y realidad virtual, militar, estudios fisiológicos y cognitivos, entretenimiento.
- **Animales robot:** mono, medusa, hormiga, libélula, pingüino, canguro, murciélago, gaviota, araña, guepardo.
- **Áreas:** mecánica, eléctrica/electrónica, control, computación, inteligencia artificial (la fuente dice «ingeniería artificial»), matemáticas, psicología, zoología y neurociencias. Ejemplo de clase: partida de tenis de mesa Timo Boll vs. un robot KUKA (Keller und Knappich Augsburg, 1898). [[Humano/Materias/Robótica/Capítulo 1]]

## 3. Historia
- Autómatas griegos; **león mecánico** de Leonardo da Vinci para Luis XII (la fuente da 1452–1519, que son las fechas de vida de Leonardo); **Hombre de Palo** de Juanelo Turriano (s. XVI, para Carlos V); autómatas de relojeros (s. XVII–XVIII) para entretener a la corte.
- **1921:** Karel Čapek estrena *R.U.R.* en Praga; «robot» viene de *robota*, trabajo forzado.
- **Isaac Asimov** popularizó el término y enunció las **tres leyes**: (1) no dañar a un humano ni permitir por inacción que sufra daño; (2) obedecer órdenes humanas salvo conflicto con la 1.ª; (3) proteger su existencia salvo conflicto con la 1.ª o 2.ª.
- **Telemanipuladores** como progenitores: Goertz (Argonne, 1948) maestro-esclavo para material radiactivo; luego servocontrol bilateral; Mosher (1958) Handy-Man con exoesqueleto.
- Engelberger visita Japón en 1968 (acuerdos Unimate). JIRA (Japón) y RIA (1974; renombrada en 1984). [[Humano/Materias/Robótica/Capítulo 1#Antecedentes Históricos]] [[Humano/Materias/Robótica/Capítulo 1#Origen y desarrollo de la Robótica]]
- **Datos IFR citados:** > 500 000 robots a mediados de los 90; 2,6 millones en 2019; 42 041 en América Latina a fines de 2017 (México 27 010, Brasil 12 373, Argentina 2238…).

**Propuesta de IA pendiente de contrastar:** las leyes de Asimov aparecen completas en el relato *Runaround* (1942, revista *Astounding*), no en *Galaxy* en 1945; el primer Unimate se instaló en General Motors en 1961 (Devol y Engelberger).

## 4. Clasificación del robot industrial
**IFR/AFRI:** secuencial, de trayectoria controlable, adaptativo, telemanipulado.

**Por generaciones (fuente):**
| Generación | Rasgos |
|---|---|
| 1.ª | Repite tareas programadas; ignora cambios del entorno |
| 2.ª | Información limitada del entorno; localiza, clasifica, detecta esfuerzos y adapta movimiento |
| 3.ª | Programación en lenguaje natural; planificación automática de tareas |
| 4.ª | Mejores sensores, control y análisis; comprende su entorno con modelos |
| 5.ª | Incorpora IA y modelos de conducta (en desarrollo) |

**Robots de servicio:** móviles o estacionarios, con uno o varios brazos, para tareas no industriales (medicina, educación, hogar, oficinas, ambientes peligrosos, espacio). **Teleoperados (NASA):** con brazos, sensores y cierta movilidad, controlados remotamente por un operador. [[Humano/Materias/Robótica/Capítulo 1#Clasificación de robot Industrial]] [[Humano/Materias/Robótica/Capítulo 1#Robots de servicio y teleoperados]]

---

# Capítulo 2. Morfología de un robot

## 5. Tipos según su morfología
Industrial (entorno estructurado), servicio (entornos no estructurados y hostiles), militar, médico (cirugía con múltiples brazos), móviles con ruedas (más comunes, eficientes), con patas o zoomórficos (menos eficientes, se adaptan al terreno), aéreos, humanoides; otros: nanorobots, educativos, juguetes, imprimibles. [[Humano/Materias/Robótica/Capítulo 2#Introducción]]

## 6. Estructura mecánica y grados de libertad
Eslabones unidos por articulaciones **lineales** (prismáticas: desplazamiento) o **rotacionales** (giro). Analogía con el brazo humano: cintura, hombro, codo, muñeca, mano. **GDL:** cada coordenada independiente para describir el estado del mecanismo. Un cuerpo libre tiene 6: 3 de traslación (arriba/abajo, izquierda/derecha, adelante/atrás) y 3 de rotación (cabeceo, guiñada, alabeo). [[Humano/Materias/Robótica/Capítulo 2#Mecanico]]

**Propuesta de IA pendiente de contrastar — configuraciones clásicas según las 3 primeras articulaciones:** cartesiana (PPP), cilíndrica (RPP), polar o esférica (RRP), angular o antropomórfica (RRR) y SCARA (RRP con ejes verticales paralelos). Se necesitan 6 GDL para posicionar **y** orientar arbitrariamente la herramienta.

## 7. Transmisiones y reductores
Las **transmisiones** llevan el movimiento de los actuadores (pesados, cerca de la base) a las articulaciones; deben ser pequeñas, ligeras, sin holguras, de alto rendimiento y soportar funcionamiento continuo. Los **reductores** adaptan par y velocidad del actuador; deben ser ligeros, de bajo rozamiento, alta reducción en un paso y alta rigidez torsional. [[Humano/Materias/Robótica/Capítulo 2#Transmisiones y Reductores]]

## 8. Actuadores
Criterios: potencia, controlabilidad, peso y volumen, precisión, velocidad, mantenimiento, costo.

| Tipo | Funcionamiento | Ventajas | Limitaciones |
|---|---|---|---|
| **Neumático** (aire 5–10 bar) | Cilindros de simple/doble efecto; motores de aletas o pistones axiales | Sencillo, robusto, barato | Poca precisión; posicionamiento solo en extremos |
| **Hidráulico** | Fluido a presión | Grandes fuerzas, estabilidad ante cargas estáticas, autolubricación | Fugas, mantenimiento, instalación compleja |
| **Eléctrico** | Motor CC (con codificador, fácil control), paso a paso (trenes de pulsos), CA síncrono sin escobillas | Solo requiere electricidad, versátil, sin límite de distancia a la fuente | Menor relación fuerza/peso que hidráulico |

[[Humano/Materias/Robótica/Capítulo 2#Actuadores]]

## 9. Sensores
**Características:** rango, precisión, sensibilidad, resolución, rapidez de respuesta, repetibilidad.

- **Internos** (estado del robot): **posición** con encoders (disco con marcas opacas radiales; ópticos) y resolvers; potenciómetros descartados por bajas prestaciones; **velocidad** realimentada al lazo de control del motor; **aceleración** a partir de fuerza y masa (F = m·a).
- **Externos** (entorno): **alcance** (distancia; navegación, evitar obstáculos), **proximidad** (salida binaria de presencia en un intervalo), **contacto** (localizar y reconocer objetos, controlar fuerza), **fuerza y torsión** (en articulación o muñeca). [[Humano/Materias/Robótica/Capítulo 2#Sensores]] [[Humano/Materias/Robótica/Capítulo 2#Tipos de sensores]]

**Ejemplo (Propuesta de IA pendiente de contrastar):** un encoder incremental de 1024 pulsos por vuelta tiene resolución 360°/1024 ≈ 0,35°; con lectura en cuadratura (×4), ≈ 0,088°.

## 10. Elementos terminales
**Pinzas (grippers):** agarre mecánico, ventosas, magnético, adhesivo, ganchos. **Herramientas:** soldadura, sopletes, atornilladores, lijas. [[Humano/Materias/Robótica/Capítulo 2#Elementos terminales]]

---

# Investigaciones temáticas

## 11. Drones
UAV/UAS/RPAS: aeronave no tripulada manejada a distancia. Historia discutida (Vietnam, Jordi Muñoz 2009); se atribuye el dron moderno a **Abraham Karem** (la fuente escribe «Karen»). **Partes:** chasis, brazos (largos = estabilidad, cortos = maniobrabilidad), motores, hélices, batería, controladora de vuelo, sensores (IMU, GPS, barómetro, velocidad del aire), cámara, *gimbal* (estabiliza la cámara), **ESC** (variadores de velocidad), estación de control, tren de aterrizaje. **Control:** sustentación por diferencias de presión de las hélices; **PID** para estabilidad; **SLAM** para navegar sin GPS; IA (redes profundas, aprendizaje por refuerzo). **Aplicaciones en Bolivia:** agricultura de precisión, minería y exploración geológica, conservación (Madidi, Kaa Iya), seguridad, mapeo territorial. [[Humano/Materias/Robótica/DRONES]]

**Propuesta de IA:** en un cuadricóptero, dos hélices giran en sentido horario y dos antihorario; variar velocidades relativas produce alabeo, cabeceo y guiñada.

## 12. Exoesqueletos
Estructuras externas que asisten o amplifican el movimiento. **Por aplicación:** médicos (rehabilitación neurológica o muscular), industriales (reducir fatiga y lesiones), militares (fuerza y resistencia). **Por estructura:** **pasivos** (sin motores; distribuyen peso; ligeros y baratos) y **activos** (actuadores eléctricos o hidráulicos; más complejos y caros). **Componentes:** estructura (aluminio, titanio, fibra de carbono), actuadores, sensores de posición y fuerza, controladores (microcontroladores en tiempo real), control por **EMG** (señales musculares) y retroalimentación háptica. [[Humano/Materias/Robótica/Exoesqueletos]]

## 13. Nanorobótica
Máquinas con componentes a escala nanométrica (~10⁻⁹ m). Hitos: Feynman (1959, *There's Plenty of Room at the Bottom*), Taniguchi (1974, término «nanotecnología»), Drexler (1986), prototipos 2000–2010 y consolidación en nanomedicina. **Partes necesarias:** forma de ser rastreado y guiado, fuente de energía y capacidad de desplazamiento. **Aplicaciones (muchas teóricas):** entrega dirigida de fármacos, electrónica y reparación de microchips, control de calidad alimentaria. **Desafíos:** energía, navegación, fabricación; **ética:** regulación y responsabilidad, vigilancia, uso como armas, empleo, consentimiento informado. Proyectos: motor de un solo átomo (Mainz), ADN origami (Ohio), nanonadadores (ETH Zúrich–Technion), «ANTs» (Cambridge). No hay nanorobots comerciales de uso clínico generalizado. [[Humano/Materias/Robótica/Nanorobótica]]

## 14. Robots militares
Dispositivos automatizados, teleoperados o autónomos, para operaciones militares; buscan eficiencia, precisión y reducir bajas. Aplicaciones: **reconocimiento y vigilancia**, **desactivación de explosivos**, **logística y transporte**, **combate y apoyo ofensivo**. La exposición plantea los desafíos éticos de su uso. [[Humano/Materias/Robótica/Robots militares]]

**Propuesta de IA pendiente de contrastar:** el debate central es sobre **sistemas de armas autónomos letales** (LAWS): responsabilidad, distinción entre combatientes y civiles, y «control humano significativo».

## Información que falta
Imágenes de las investigaciones, ejemplos concretos de robots militares (los apartados «Ejemplo:» están vacíos), contenido de TAREAS.

## Fuentes registradas

- [[Humano/Materias/Robótica/Capítulo 1]]
- [[Humano/Materias/Robótica/Capítulo 2]]
- [[Humano/Materias/Robótica/DRONES]]
- [[Humano/Materias/Robótica/Exoesqueletos]]
- [[Humano/Materias/Robótica/Nanorobótica]]
- [[Humano/Materias/Robótica/Robots militares]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
