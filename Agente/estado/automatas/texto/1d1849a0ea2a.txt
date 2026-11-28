# Lenguajes
## Definición 1: Secuencia
sea X un conjunto. el conjunto de secuencias sobre X, llamado X*, se define como sigue:
* ɛ es una secuencia llamada secuencia vacía y
* si xs es una secuencia y x es un elemento de X, entonces x:xs es también una secuencia.
* nada más es una secuencia sobre X
Se remarca dos cosas importantes sobre la definición de un conjunto X*:
1. Es una instancia de un patrón de definición muy común, definido por inducción.
2. corresponde casi a la definición del tipo ***[X]*** de listas de elementos de un tipo x en haskell, a excepción de la clausula final.
Ejemplos:
![[AutomatasEjemplo1.excalidraw|1000]]
## Definición 2: Alfabeto, lenguaje, Frase
- Un alfabeto es un conjunto finito de símbolos (Se simbolizan con T):
	- El alfabeto romano tradicional {a,b,c,,d...z}
	- el alfabeto binario {0,1}
	- conjunto de palabras reservadas {if,else,elif,for,while,return}
- Un lenguaje es un subconjunto de T*, para algún alfabeto T.
	- T*, o (conjunto vacío), {epsilon}
- Una frase es un elemento de un lenguaje.
	- Si se tienen un lenguaje, cada una de las secuencias se llamará frase 
## Definición 3: Operaciones de un lenguaje
Sean L y M lenguajes sobre el alfabeto T, entonces: 



asterisco ( * ) es la clausura reflexiva transitiva
suma ( + ) es la clausura positiva

# Practica 1
![[automatasPractica1.excalidraw|1000]]

# Gramáticas 
Es complicado manipular conjuntos y probar sus propiedades, para ello introducimos definiciones sintácticas de conjuntos. **Una gramática es un conjunto de reglas**
## Definición 4: Palindromes por inducción
* La cadena vacía, es un palindrome;
* las cadenas que consisten de un solo carácter, a, b y c son palíndromes,
* si P es palindrome; entonces las cadenas obtenidas por la adición adelante y atrás son palindromes también, como:
	* aPa
	* bPb
	* cPc
Se puede formar diferentes palindromes con este alfabeto por definición inductiva

### Reglas concretas
Utilizando reglas de deducción podemos escribir la defición inductiva para PAL como sigue:


desde las reglas concretas podemos formar lo que es una gramática P -(produce) > a (por ejemplo)



**Simbolos terminales: son
Simbolos no terminales: son letras **

## Definición 5: Gramáticas libres de contexto
una gramática libre de contexto G es una tupla de 4 elementos (T,N,R,S) donde:
- T es un conjunto finito de símbolos terminales;
- N es un conjunto finito de símbolos no terminales;
- R es un conjunto finito de reglas de producción. Cada producción tiene la forma A -> (alpha)


# Árboles de Análisis
es la forma de ver graficamente una derivación
## Gramática ambigua
esta es una gramática que tiene problemas, una gramatica es ambigua cuando existen 2 o más derivaciones más a la izquierda

# Transformaciones gramáticas
## Factorización a la izquierda
cuando se tiene n cantidad de partes comunes de reglas, se deja su terminal y no terminal en donde se crea un nuevo símbolo no terminal, este nuevo símbolo no terminal es encargado de producir todo lo que esta después de ambas reglas.
![[Pasted image 20250712165449.png|1000]]
## Eliminando Recursion a la izquierda