13/03
# Generación de números aleatorios 
La aleatoriedad es fundamental, pero existen realmente mas que solo elementos determinista, existe de manera intrínseca. La mejor manera de expresar la aleatoriedad es a través de los números. Hay diferentes formas de obtener los números aleatorios una de ellas es medir estos fenómenos, se debe identificar un factor o comportamiento fortuito o incierto que sea medible, para ello se necesita equipos que determinen que sea un fenomeno aleatorio y otro que pueda medir el fenómeno. 
Otra forma de tener números aleatorios es comprandolas. Una de estas empresas en Rand la cual proviene el termino Random. 
*El sentido común siempre lleva por buen camino*
Nos encargaremos del estudio de números Pseudoaleatorios

 **PSEUDOALEATORIO**
	Son números casi aleatorios que cumplen algunas condiciones. 
**Caracteristicas de nros aleatorios** 
	1. importa ver que tienen de caracteristico estas formulas, trabajar con formulas (evaluar) involucra resultados, las formulas se pueden programar. 
	2. verificar que las formulas sean sencillas.
	3. verificar que las formulas sean implementables
	estas formulas están hechas de forma recursiva, osea, se tiene un alto consumo de recurso, aun así, se busca un equilibrio en los recursos utilizados. Deberiamos poder controlar la decisión. Está dentro del entorno controlado. 
	muy aparte existen dos características:
	- Independecia
	- Informalidad
# Generador congruencial mixto
Los generadores más importantes son concurrentes. 
![[IMG_20240313_080257.jpg]]
18/03
![[IMG_20240318_143136.jpg]]
![[IMG_20240318_144505.jpg]]
necesitamos que se cumplan las siguientes propiedades:
	1. "c" y "m" deben ser primos entre si. ejemplo anterior: c=7 ^ m=8 son primos entre si (si no existe coincidencia en la descomposición de dichos numeros son primos entre si) :
		c=7 ≈ 7
		m=8≈ 2 * 2  * 2
		son primos entre si
	2.  todo primo que divide "m" también debe dividir a "a-1".
		m=8, primos que dividen a "m" : 2
		2 divide a "a-1=5-1=4"? si
	3. si "m" es múltiplo de 4 entonces "a-1" también debe serlo. 
		m=8 es multiplo de 4? si
		a-1=5-1=4 es multiplo de 4? si

**Generador Congruencial Multiplicativo***
	![[IMG_20240320_070627.jpg]]

**Propiedades**
	![[IMG_20240320_074436.jpg]]
	![[IMG_20240320_074440 1.jpg]]