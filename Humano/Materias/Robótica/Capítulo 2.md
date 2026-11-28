# Morfología de un Robot
## Introducción 
¿Qué es un robot? 
Robota = trabajo.
Origen: necesidades flexibilizar los procesos de producción.
Manipulador multifuncional y reprogramable diseñado para mover materiales, piezas, herramientas o dispositivos especiales, mediante movimientos programables y variables que permitan llevar a cabo tareas diversas.
Existen variis tipos de robot:1
- Robot industrial: Son máquinas capaces de realizar tareas mecánicas y repetitivas de una manera muy eficiente y con costes reducidos. El entorno de trabajo de estos robots es completamente estructurado.
- Robot de servicio: Son máquinas capaces de proporcionar servicios directamente a los miembros que forman la sociedad. Los robots de servicios se utilizan para reemplazar al hombre en entornos no estructurados y hostiles.
- Robots militares: Son robots con aplicaciones militares específicas en los que se pueden encontrar un gran abanico de morfologías. Suelen ser robots que asisten o guían al ejército.
- Robots médicos: Son robots con aplicaciones, principalmente en el campo de la cirugía, en las que se hace uso de la precisión de múltiples brazos robóticos para asistir al cirujano en las operaciones.
- Robots Móviles: 
	- Robots con ruedas: Son el tipo de robot móvil más común se utilizan frecuentemente para el transporte de materiales mercancías y o personas. Las reglas proporcionan a este tipo de robot una movilidad con una alta eficiencia.
	- Robots con patas o zoomórficos: Se asemejan a la Morfología de los animales terrestres con patas. tienen baja eficiencia en su movilidad, pero se adaptan a los terrenos. 
	- Robots aéreos: Robots que vuelan de forma no tripulada o por control remoto. TñMayormente tienen aplicación militar
	- Robots humanoides o androides: imitan determinadas habilidades del ser humano. 
	- Otros tipos de robots:
		- Nanorobots. 
		- Robots educacionales. 
		- Juguetes Robóticos. 
		- Robots imprimibles
		- Robots antropomorficos. 

## Elementos de un robot
### Mecanico
Mecánicamente, un robot está formado por una serie de elementos o eslabones Unidos mediante articulaciones que permiten el movimiento. El movimiento de cada articulación puede ser desplazamiento, de giro o una combinación de ambos. los puntos Una articulación puede ser:
	- Lineal si es un eslabón desliza sobre el eje solidario a deslabón anterior.
	- Rotacional en caso de que un eslabón gire en torno a un eje solidario al eslabón anterior.
La Constitución física de los robots industriales guardadas ciertas similitud con la anatomía de las extremidades del cuerpo humano. (cintura, hombro, brazo, codo, antebrazo, muñeca, manos y dedos). Cada articulación provee de grados de libertad al robot, se denomina GDL a cada coordenada independiente que es necesario para describir el estado del sistema mecánico del robot. 
Los seis tipos de articulaciones grados de libertad, se detallan a continuación:
- Tres de traslación
	Arriba abajo, izquierda derecha y adelante atrás. 
- tres de rotación
	Cabecear, girar a la izquierda derecha y Rodar.
### Transmisiones y Reductores
Las transmisiones son los elementos que transmiten el movimiento desde los actuadores hasta las articulaciones, Ya que los actuadores normalmente son pesados, suelen estar más cerca de la base del robot. En cambio, los reductores son encargados de adoptar El par y la velocidad de la salida del actuador a los valores adecuados. Dado que robot mueve su extremo con aceleraciones elevadas, es de Gran importancia reducir al máximo su momento de Inercia. Un sistema de transmisión tiene las siguientes características:
- Debe tener un tamaño y peso reducido. 
- No debe tener juegos u holguras considerables. 
- Se debe buscar transmisiones con gran rendimiento. 
Es importante que el sistema de transmisión no altere el movimiento que transmite. El sistema de transmisión debe ser capaz de soportar un funcionamiento continuo. 

Se precisa deductores de bajo peso comandos deducido tamaño, bajos rozamiento y que al mismo tiempo sean capaces de realizar una seducción elevada de velocidad en un único paso. Los eructores tienen una velocidad máxima de entrada admisible, que cómo regla general aumenta a medida que disminuye el tamaño del motor. Los erectores deben tener una alta rigidez torsional, definida como el par que hay en que aplicar sobre el eje de salida para que, manteniendo un bloque de entrada, aquel gira un ángulo unitario.
### Actuadores
Los actuadores tienen por misión general el movimiento de los elementos de ese voto según las órdenes dadas por unidad de control. Los actuadores utilizados en su ética emplean energía neumática, hidráulica o eléctrica. Cada uno de estos sistemas representa características diferentes. Sus características a considerar son:
- Potencia
- Controlabilidad
- Peso y Volumen
- Precisión 
- Velocidad 
- Mantenimiento 
- Coste
Se clasifica en 3 grupos, según la energía:
- Neumáticos: la fuente de energía es aire a presión entre 5 a 10 bar, hay dos tipos de actuadores neumáticos 
	- Cilindros neumáticos: Movimiento lineal de un émbolo debido a diferencias de presión en ambos lados del cilindro. Existen dos clases: simple efecto y doble efecto. Posicionamiento en los extremos y dificultad de posicionamiento continuo. 
	- Motores neumáticos: Se consigue el movimiento de rotación de un eje mediante el aire a presión. Existen dos tipos los cuales son:
		- Motores de aletas rotativas: al entrar al aire a presión en uno de los compartimentos, formados por dos aletas y la carcasa, estas tienen a girar hacia un sentido.
		- Motores de pistones axiales: tienen un eje de giro solidario a un tambor que se obliga a girar por la fuerza que ejercen varios cilindros.
	- Actuadores neumáticos: los actores neumáticos no consiguen una buena precisión del posicionamiento. Su sencillez y robustez hacen adecuado su uso en aquellos casos en los que sea suficiente un posicionamiento en dos situaciones diferentes. Estas instalaciones neumáticas son frecuentes y existen en muchas fábricas donde se da cierto grado de automatización.
- Hidráulicos: La precisión obtenida en este caso es mayor que los actores neumáticos. Permite desarrollar elevadas fuerzas, estabilidad frente a cargas estáticas, Es capaz de soportar cargas, Como el peso y una posición ejercida sobre su superficie y Es destacable su elevada capacidad de carga, auto lubricación y robustez. Sin embargo las elevadas precisiones a las que se trabaja proporcionan la existencia de fugas de aceite, de difícil mantenimiento e instalación especial. 
- Eléctricos: Es un traductor que transforma señales eléctricas en movimientos mecánicos. Entre sus características generales se tiene:
	- Solo requieren de energía eléctrica.
	- Como solo se necesita cables para transmitir las señales son muy Versátiles.
	- No hay restricciones de distancia entre la Fuente de Poder y el actuador.
	Existen 3 tipos de motores:
	- Motores de Corriente continua: los más usados por un coodificador de posición de fácil control. 
	- Motores paso a paso: la señal de control son trenes de impulsos que actuan rotativamente sobre electroimanes. 
	- Motor de corriente alterna: Construcción de rotores sincronos sin escobillas, uso de convertidores estáticos, empleosde microelectronica. 
### Sensores
Para conseguir que un robot realice su tarea con la adecuada precisión y velocidad será preciso que tenga conocimiento de su propio estado como del Estado del entorno. Un sensor es un dispositivo eléctrico y o mecánico que convierte magnitudes físicas en valores medibles de dicha magnitud.
### Características de los sensores
- Rango de medida: dominio en la magnitud medida en el que puede aplicarse el sensor.
- Precisión: es el error de medida máximo esperado.
- Sensibilidad de un sensor.
- Resolución: mínimo variación de la magnitud de entrada que puede apreciarse a la salida. 
- Rapidez de respuesta: puede ser un tiempo fijo o depende de cuánto varía la magnitud a medir. 
- Repetibilidad: error esperado al repetir varias veces la misma medida.
### Tipos de sensores
#### Sensores internos
sensores integrados en la estructura mecánica del robot, que dan información del estado del robot. Esta información es relativa a su posición, velocidad y aceleración. 
- Sensores de posición: para el control de la posición angular se emplean los denominados en coders y resolvers. Los potenciómetros dan bajas prestaciones por lo que no es emplean.
	- codificadores angulares de posición encoders: los codificadores ópticos o encoders constan en su forma más simple de un disco transparente con una serie de marcas opacas colocadas radialmente y equidistantes entre sí.
- Sensores de velocidad: la captación de velocidad se hace necesaria para mejorar el comportamiento Dinámico de los actuadores. La información de la velocidad de movimiento de cada actuador se realimenta normalmente a un bucle de control analógico implementado en el propio acondicionador del motor.
- Sensores de aceleración: utilizando un sensor de fuerza, si medimos la fuerza y conocemos la masa se aplica el segundo principio de Newton y se calcula la aceleración.
#### Sensores externos
El principal objetivo es proporcionar información sobre los objetos en el entorno de robot. Los sensores de estado externo operan con la detección de variables tales como: el alcance, la proximidad, contacto y no contacto. La detección externa, se utiliza para el guiado de robot, así como para manipulación e identificación de objetos.
- Detección de alcance: un sensor de alcance mide la distancia desde un punto desde referencia hasta objetos en el campo de operación del sensor. Los seres humanos estiman la distancia por medio de procesamiento visual estereográfico. Los sensores de alcances se utilizan para la navegación de robots y para evitar obstáculos, para aplicaciones más detalladas en las que se desean las características de localización y forma en general de los objetos en el espacio. 
- Detección de proximidad: los sensores de proximidad suelen tener una salida binaria que indica la resistencia de un objeto dentro de un intervalo de distancia.
- Sensores de contacto: estos sensores se utilizan en robótica para obtener información asociada con el contacto entre una mano manipuladora y objetos en el espacio de trabajo. Toda información puede utilizarse, para la localización y el reconocimiento del objeto, así como para controlar la fuerza ejercida por un manipulador sobre un objeto dado.
#### Detección de fuerza y torsión
Los sensores de fuerza y torsión se utilizan para medir de las fuerzas de reacción desarrolladas en la superficie de separación entre conjuntos mecánicos. Los métodos principales para realizar esta operación son los de detección de articulación y muñeca. Un sensor de articulación mide los componentes cartesianos de la fuerza y de la torsión que actúan sobre una articulación. Para una articulación impulsada por un motor de corriente continua, la detección se realiza simplemente midiendo la corriente del inducido.
### Elementos terminales
Para las aplicaciones industriales, las capacidades del robot básico deben aumentarse. Esos dispositivos como los periféricos del robot punto en robótica, el término de actuador final se utiliza para describir la mano o herramienta que está unida a la muñeca. Salto de línea el actuador final representa la herramienta especial que permite al robot de uso general realizar una aplicación particular. Los actuadores finales pueden dividirse en dos categorías:
- pinza grippers 
- herramientas 
Las pinzas se utilizan para tomar un objeto normalmente la pieza de trabajo. Una herramienta se utiliza como actuador final en aplicaciones donde se exija al robot realizar operaciones. 
- Pinzas: se utilizan para agarrar y sostener objetos, se distingue entre sus mecanismos de agarre (mecánico, ventosas, pinzas magnéticas, adhesivas, ganchos, etc.)
- Herramientas: el robot puede realizar operaciones de uso de herramientas (pinzas de soldadura, sopletes, cucharones, atornilladores, lijas, etc.).