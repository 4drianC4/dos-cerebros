# Expresión
**Una expresión es una frase de programa que es evaluada** cuyo objetivo es producir un valor, la expresiones están compuestas de varias maneras:
- Ordenes de evaluación de operadores y operandos.
- reglas de asociatividad y precedencia del lenguaje.
Las expresiones aritméticas, constan de operadores, operandos, paréntesis, y llamadas a funciones
Un operador puede ser unario, binario o ternario.
En Scheme y Lisp los operadores son prefijos, la mayoria de los operadores unarios son prefijos como en C y todos los que están basados en C los operadores -- o ++ son prefijos o postfijos.
![[expresiones.excalidraw]]
# Cuestiones de diseño de las expresiones aritméticas
- ¿Cuales son las reglas de precedencia de los operadores?
	como por ejemplo el orden de calculo para calcular el promedio de la materia (pp + sp) / 2
- ¿Cuáles son las reglas de asociatividad de los operadores?
$$
	((e+3)*a/b)/(b*6)
$$
- ¿Cuál es el orden de evaluación de los operandos?
	cuál se hará primero?: 
	$$
	 *  /  sqrt ^_ 
	$$
- ¿Existen restricciones sobre los efectos secundarios de la evaluación de operandos?
- ¿Permite el lenguaje la sobrecarga de operadores definida por el usuario?
- ¿Qué mezcla de tipos se permite en las expresiones?
# Orden de evaluación de los operadores
el valor de una expresión en parte depende de un orden de evaluación de los operadores de la expresión, como en la aritmética, se resuelve de izquierda a derecha pero con una prioridad.

Ruby (un lenguaje multiparadigma)
## Asociatividad
considere a - b + c - d
si existe el mismo nivel de precedencia, cuando esto ocurre las reglas de asociatividad responden la pregunta de cuál se evalúa primero, un operador puede tener asociatividad izquierda o derecha, sea que, el operador de la izquierda se evalúa primero
# Tipos de expresiones
Un operador puede ser visto como la denotación de una función.

## Expresiones condicionales
son expresiones de evaluación que usa subexpresiones
```
if x>y then y else x
```
En un lenguaje de programación imperativo:

----
## Accesos constantes  y variables
```
expresion comando o expresion con efectos colaterales
por que a modifica el almacen
final double pi=3.1416
double r,a
r=10.8
a=pi*r*r
```
---

# Variable
Una variable es un objeto que contiene un valor, puede ser modificado e inspeccionado cuando sea necesario.
Puede representar algún estado de un objeto en el mundo real, como el número de la población actual en Cochabamba, el estado civil de Maria, el salario del portero, etc.
Esta es una característica de los lenguajes de programación iperativos.
# Modelo abstracto de almacenamiento
- Un **almacén** es una colección de *celdas* o localizaciones de memoria
- Una *celda* tiene un estado actual libre o asignado
- Cada celda asignada tiene un contenido actual, el cuál es un valor almacenable o indefido.
- Tiempo de vida de una variable, cuando existe una restricción de almacen se prefiere liberar el espacio, una variable esta viva si su respectivo bloque está activo.
# Tipos de variables
---
# Variable arreglo 
![[Arreglos.excalidraw|1000]]
# Variables pila
las variables pila o variables de monton son variables que pueden ser creadas y eliminadas en cualquier momento, su acceso es a traves de punteros
![[Pasted image 20250917120110.png]]

# Referencias colgantes
![[referencias-colgantes.excalidraw|1000]]
# Comandos
es una frase de programacion que sera ejecutada para actualizar variables
![[Comandos.excalidraw|1000]]
# Expresion comando
