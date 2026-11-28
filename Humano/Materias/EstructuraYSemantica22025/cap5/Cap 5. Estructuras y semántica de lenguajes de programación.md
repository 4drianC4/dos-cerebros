# Subprogramas bajo el paradigma de programación imperativa
Parte de lo que se verá en este capitulo es lo que conocemos como procedimientos, así como también parte del paradigma funcional
# Introducción 
"Divide et impera significa divide y vencerás"
Una definición de subprograma describe la interfaz y las acciones de la abstracción del subprograma (algoritmo).
Una llamada o subprograma es la solicitud explicita de que se ejecute un subprograma específico
La abstracción es un fundamento de varias disciplinas. se trata de tomar aquella información relevante para resolver el problema.
![[introduccion.excalidraw|1000]]
# Características generales
Cada subprograma tiene un único punto de entrada
La unidad del programa donde se ha efectuado la llamada se suspende durante la ejecución del subprograma llamado, lo que implica que solo hay un subprograma en ejecución
El control siempre ingresa al origen de la llamada cuando finaliza la ejecución
# Definiciones Básicas

# Función
Es una expresión que luego será evaluada, el resultado puede ser algo tan simple como un entero o puede que devuelva otra función.
![[funcion.excalidraw|10000]]
# Procedimiento 
cuando se ejecuta un comando siempre el objetivo será actualizar el almacén  o variable
![[Pasted image 20250924092912.png]]
# Parámetros formales y parámetros actuales
Los parámetros, son valores o variables que se utilizan para transmitir información a funciones o procedimientos. 
Los parámetros formales son variables definidas en la cabecera de la funcion o procedimiento que actuan como marcadores de posición para recibir datos
Parámetros actuales son valores reales concretos que se envían al llamar una función
# Parámetros y Argumentos
![[ParametrosyArgumentos.excalidraw|1000]]
# Mecanismo de paso de parámetros
## Por Copia
- Paso de parámetro por valor (c++ y sus LP hijos)
- Paso de parámetro por resultado ADA
- Paso de parámetro por valor-resultado o.o. c++
## Por Definición (O por enlace)
## Teoría
![[Mecanismodepasodeparametros.excalidraw|1000]]
# Mecanismo de paso de parámetros por definición
![[PasoDeParametrosPorDefinicion.excalidraw|1000]]
# Parámetros con Valores Predeterminados
------

# Orden de evaluación
## Orden de evaluación normal
## Orden de evaluación perezoso
## Orden de evaluación voráz

## Teoria
¿En qué momento se evalúa el parámetro actual?
Cosiderando:
```
fn sqr (n : int) = n * n;
```
![[OrdenDeEvaluacion.excalidraw|1000]]
# La propiedad de Church-Rosser
si hay una expresion que puede ser evaluada de manera consistente entonces sin importar el orden de evaluacion siempre deberia dar el mismo resultado
## Función estricta
necesita evaluar el parametro para devolver el resultado
sqr(n) = n * n
second x y = y
# Efectos colaterales
![[efectoColateral.excalidraw|1000]]

# Orden de evaluación perezosa

* La evaluación de orden normal claramente es ineficiente por el mismo argumento evualado varias veces,si el valor argumento siempre será el mismo
* En la evaluación perezosa
* 