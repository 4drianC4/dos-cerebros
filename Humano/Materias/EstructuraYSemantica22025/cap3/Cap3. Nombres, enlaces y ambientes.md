para hacer pruebas no es necesario usar un compilador instalado idione

# Nombre(Identificador)
El termino identificador su termino se refiere a un nombre, se usa indistintamente con un nombre.
![[Identificador.excalidraw|1000]]
## Problemas de diseño
¿Los lenguajes se distinguen entre mayúsculas y minúsculas?
¿Cómo serán las palabras reservadas o palabras claves, tendrán alguna diferencia?
Los nombres en los lenguajes de programación tienen la misma forma
Hay lenguajes donde las variables empiezan con un símbolo que especifica su tipo.

# Enlaces y Ambientes
![[EnlacesYAmbientes.excalidraw|10000]]

# Bloque
# Alcance o Ámbito
![[Alcance.excalidraw|1000]]
# Contextos de los identificadores
## Ocurrencia de enlace
es la ocurrencia de identificador en donde fue declarado
## Ocurrencia aplicada
es la ocurrencia del identificador donde se denota
```
a+1
cout<<a;
```
# Reglas sobre los alcances
![[ReglasdeAlcances.excalidraw|1000]]
### Enlace estático o ámbito estático
El cuerpo de la función es **evaluado en un ambiente de la definición de la función**
### Enlace dinámico
El cuerpo de la función es **evaluada en el ambiente de la llamada de la función**
# Declaración
Una declaración es una frase de programa que será elaborada para **producir enlaces**.
## Tipos de declaraciones
### Definiciones
es una declaración simple donde solo produce enlaces
```
public const int MESES = 12;
```
Usamos definiciones para constantes o nombres de funciones
### Declaraciones de variables y tipos
```
var n = 3; // equivalente a int n=3
var cad = "Prueba" // equivalente a string cad="Prueba"
var dosPi = 2 * Math.Pi; // dosPi es de tipo double
```
# Tipos de declaraciones
## Declaraciones colaterales
la palabra colateral se utilizará varias veces de diferentes tipos (como expresiones colaterales, comando colateral, efectos colaterales), las declaraciones colaterales tienen una sintaxis como: D1 and D2 es una declaracion colateral ya que no solo es D1 o D2 son lo mismo, pero son independientes una de otra .
![[declaracionColateral.excalidraw|1000]]
## Declaraciones secuencial
Debemos dejar que los enlaces que se generen en D1 se puedan utilizar en D2
![[DeclaracionSecuencial.excalidraw|1000]]
## Declaraciones Recursivas
Es una que usa los mismos enlaces que se producen
![[DeclaracionesRecursivas.excalidraw|1000]]
# Clases de bloques según su contenido
Pueden existir declaraciones globales y locales en relación a su bloque.
## Bloque comando
es algo que modifica el almacén, contiene una declaración y un comando
![[BloqueComando.excalidraw|1000]]
## Bloque expresión
![[bloqueExpresion.excalidraw|1000]]