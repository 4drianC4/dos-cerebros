En este capítulo se verán diferentes lenguajes para ver los conceptos a dictar
![[Cap2p1.excalidraw|1000]]
**Un valor** es una entidad que es parte de un programa y esa entidad puede ser parte de:
* una expresión 
* se puede evaluar sea que puede ser un parámetro de entrada o salida
* puede ser un componente de una estructura de datos
***Un Tipo*** es un conjunto de valores sobre el cual se pueden aplicar ciertas operaciones y que el resultado daría otro valor que pertenece al mismo conjunto. Este puede tener:
* {True, False} = Bool
* {-10, -9, -8, -7,...,10} =Enteros pequeños
### ¿Esto es un tipo?
{true, 'a', 1, 2} no es un tipo primitivo pero si uno compuesto
![[Division de tipos.canvas|Division de tipos]]
# Tipos primitivos
Cuando se habla de tipos primitivos, se tienen valores los cuales no pueden ser descompuestos
![[Pasted image 20250825123518.png]]
# Tipos Compuestos
Un tipo compuesto es aquel cuyos valores son compuestos o estructurados a partir de otros valores simples.
![[Pasted image 20250827114414.png]]
## Producto cartesiano
![[productoCartesiano.excalidraw|1000]]
![[TiposCompuestos.excalidraw|1000]]
## Union Disyunta
![[Union Disyunta.excalidraw|1000]]
![[UnionDisyuntaRep.excalidraw|10000]]
## Mapeo
![[Mapeos.excalidraw|1000]]
## Conjunto Potencia
![[ConjuntoPotencia.excalidraw|1000]]
## Tipos Recursivos
Cuando pensamos en recursividad pensamos en los fractales, una funcion recursiva para ser definida se hace en funcion de si misma
![[TiposRecursivos.excalidraw|1000]]
# Cadenas
## ¿Deberían las cadenas ser valores primitivos o compuestos?
En Java, Python, Prolog las cadenas son valores compuestos
en ADA las cadenas son un arreglo de caracteres
En prolog las cadenas son listas de caracteres
En Java y C# las cadenas son clases
## ¿Qué operaciones deberían proveerse?
Típicamente las operaciones de cadena son prueba de igualdad, concatenación, selección de caracteres y el ordenamiento lexicográfico.
ejemplo: 
	![[Ejemplo cadena.excalidraw|1000]]
## Diferencia entre arreglo y lista
En un arreglo se usa indexacion
En una lista no puedo acceder al indice, en cambio se hacen recorridos

# Verificación de tipos 
![[VerificacionDeTipos.excalidraw|1000]]
# Preguntas de repaso y ejercicios
![[ResolPractica.excalidraw|1000]]