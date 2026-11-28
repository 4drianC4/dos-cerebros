# Lenguaje de programación
Un lenguaje de programación es aquel que comprende una serie de notaciones para describir instrucciones en forma legible, tanto para la computadora como para otros profesionales del área. 
# Traductores
algunos conceptos:
- El código fuente: es el texto original escrito por el programador en un lenguaje de programación en alto nivel. 
- El código objeto: Está compuesto por un conjunto de datos escritos en un lenguaje de tipo binario o código máquina obtenidos de la traducción del código fuente. 
- El código ejecutable: es un conjunto de códigos generados que la máquina entiende. 
## Existen dos tipos de traductores:
- Un compilador: es un programa que traduce un lenguaje de alto nivel al lenguaje máquina de una computadora. un compilador traduce un programa en bloque. Un programa compilado indica que ha sido traducido y está listo para ser ejecutado. 
- Un intérprete: realiza la operación de compilación paso a paso, los intérpretes ejecutan un programa línea por línea. Para cada sentencia se realiza una traducción, se ejecuta y se procede con la siguiente sentencia. 
# Entornos de programación
Un entorno de programación es una colección de herramientas usadas en la producción de software, esta colección de herramientas pueden comprender desde un editor de texto, enlazador, compilador, etc.
# ¿por qué estudiar los conceptos de lenguajes de programación? 
- cada vez hay más requerimientos de software, ya sea para resolver nuevos problemas o por que la tecnología avanza, para cada situación hay un lenguaje de programación adecuado. 
- Relacionar los conceptos con el diseño del lenguaje de programación, incrementa la habilidad para aprender nuevos lenguajes. 
- Es difícil expresar y precisar ideas cuando el conocimiento del. vocabulario es limitado, lo mismo sucede connlos programadores, a veces están restringidos o condicionados por las particularidades o por las facilidades del poder expresivo de los lenguajes de programación. 
- Aumenta el conocimiento para diseñar nuevos lenguajes. 
- Actualización constante, entender los conceptos de los lenguajes de programación ayudan a comprender los lenguajes del futuro.
- Para comprobar la validez de las ideas en la computadora surgen nuevos lenguajes de programación. 
- Problemas específicos. Existen muchos lenguajes de programación variados que sirven para variados usos. 
- Nuevos lenguajes surgen conforme hay nuevos requerimientos. 
# Paradigmas de lenguajes de programación 
Un paradigma de programación implica una metodología o filosofía para la construcción de un programa, como consecuencia se tienen distintos estilos de programación y variadas soluciones a un problema.
## Paradigma Imperativo
describe la programación como una secuencia de instrucciones o comandos que cambian el estado de un programa. 
## Orientado a objetos
encapsula el estado y las operaciones en objetos, se resuelve comunicando los objetos a través de mensajes. Su ventaja es la reutilización de  código y facilidad para soluciones a los problemas 
## Funcional
la computación evalua funciones matemáticas, evita declarar y cambiar datos. Permite resolver ciertos problemas de forma. 
## Lógico 
se basa en reglas lógicas para responder consultas planteadas al sistema y resolver los problemas. su concepto fundamental es Aserciones o confirmaciones, clausulas de Horn y relaciones prolog. 
-------------- DIAPO 2 ----------------
# ¿Cómo elegimos el lenguaje de programación?
## Criterios de evaluación de un lenguaje
![[IMG-20241019-WA0004.jpg]]
## Legibilidad 
- La facilidad con la que se pueden leer y entender los programas.
- Las construcciones del lenguaje se diseñaban más desde el punto de vista del ordenador que de los usuarios del mismo. Sin embargo, en los años 70 se desarrolló el concepto de ciclo de vida de software.
- Dado que la facilidad de mantenimiento viene determinada en gran medida por la legibilidad de los problemas, esto se convirtió en una importante medida de la calidad de los programas y los lenguajes de programación. 
Se pasó de una orientación hacia la máquina a una orientación hacia el ser humano. 
### Simplicidad
Un lenguaje con un gran número de construcciones básicas es más difícil de aprender que uno con un número menor. La característica que complica un lenguaje de programación es la multiplicación de funciones, es decir, tener más de una forma de realizar una determinada operación. Por ejemplo, en Java, un usuario puede incrementar una simple variable entera de cuatro maneras diferentes:
Count = Count +1
Count + 1 = 1
Count ++
++ count
- **Sobrecarga de operadores**: en la que un solo símbolo de operador tiene más de un significado. Aunque esto es a menudo útil, puede llevar a una reducción de la legibilidad si se permite a los usuarios crear su propia sobrecarga y no lo hacen de forma sensata. Por ejemplo el operador +, para número, para arreglos, etc.
### Ortogonalidad
La ortogonalidad en un lenguaje de programación significa que un conjunto relativamente pequeño de construcciones primitivas puede combinarse en un número relativamente pequeño de maneras para construir las estructuras de control y de datos del lenguaje.
La falta de ortogonalidad provoca excepciones a las reglas del lenguaje. Por ejemplo, en un lenguaje de programación que admita punteros, Debería ser posible definir un puntero que apunte a cualquier tipo específico definido en el lenguaje. Sin embargo, si no se permite que los punteros apunten a matrices, no se podrá definir muchas estructuras de datos potencialmente útiles definidas por el usuario.
La ortogonalidad está estrechamente relacionada con la simplicidad: cuando más ortogonal sea el diseño de un lenguaje, menos excepciones requieren las reglas del lenguaje.
Como ejemplos de la falta de la ortogonalidad en un lenguaje de alto nivel coma considere las siguientes reglas y excepciones en C. aunque C tiene dos tipos de datos estructurados, las matrices y los registros (estructs) , los registros pueden ser devueltos desde las funciones pero las matrices no. 
### Tipos de datos
La presencia de facilidades adecuadas para definir tipos y estructuras de datos en un lenguaje es otra ayuda importante para la legibilidad.
Por ejemplo, en la versión original de C podríamos tener una asignación como la siguiente:
timeout = 1
en un lenguaje que incluya tipos booleanos, tendríamos lo siguiente:
timeout = true
### Diseño sintáctico
La sintaxis, o forma, de los elementos de un lenguaje tiene un efecto significativo en la legibilidad de los programas. Ejemplos de elecciones de diseño sintáctico que afectan a la legibilidad: P, Forma y significado,
## Escribilidad (capacidad de escritura)
La capacidad de escritura es una medida de la facilidad con la que se puede utilizar un lenguaje para crear programas para un dominio de problemas elegidos. La mayoría de las
características del lenguaje que afectan a la legibilidad también afectan a la escritura.
### Simplicidad y ortogonalidad
Un número menor de construcciones primitivas y un conjunto consistente de reglas para combinarlas (es decir, ortogonalidad) es mucho mejor que simplemente tener un gran número de primitivas. Un programador puede diseñar una solución a un problema complejo tras aprender sólo un conjunto sencillo de construcciones primitivas.
### Expresividad
Podría referirse a varias características dependiendo del tipo de lenguaje (operadores potentes, formas convenientes para especificar cálculos u otras operaciones).
Por ejemplo, la inclusión de la sentencia for en Java hace que la escritura de bucles de conteo sea más fácil que con el uso de while, que también es posible. Todo ello aumenta la capacidad de escritura de un lenguaje.
## Fiabilidad 
Un programa es fiable si funciona según sus especificaciones en todas las condiciones. Los siguientes puntos describen varias características del lenguaje que tienen un efecto significativo en la fiabilidad de los programas en un lenguaje determinado:
### Comprobación de tipos
La comprobación de tipos es simplemente la comprobación de errores de tipo en un programa dado, ya sea por el compilador o durante la ejecución del programa.
Ejemplo, el diseño de Java requiere la comprobación de los tipos de casi todas las variables y expresiones en tiempo de compilación. Esto elimina prácticamente los errores de tipo en
tiempo de ejecución en los programas Java.
### Manejo de excepciones
La capacidad de un programa para interceptar errores en tiempo de ejecución (así como otras condiciones inusuales detectables por el programa), tomar medidas correctivas y luego continuar es una ayuda obvia para la fiabilidad. Ada, C++, Java y C# incluyen amplias capacidades para el manejo de excepciones.
### El aliasing
es tener dos o más nombres distintos en un programa que pueden ser usados para acceder a la misma celda de memoria. Ahora se acepta generalmente que el aliasing es una
característica peligrosa en un lenguaje de programación.
### Legibilidad y escritura
Tanto la legibilidad como la capacidad de escritura influyen en la fiabilidad.
Cuanto más fácil sea escribir un programa, más probable será que sea correcto. Los programas difíciles de leer son difíciles de escribir y de modificar.