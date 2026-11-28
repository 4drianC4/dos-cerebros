07/03
test case = 
- Entrada
	- Salida esperada
	- Salids real
- Ambas se deben validar

**CLASES DE EQUIVALENCIA** 
Sugerencias para identificar cantidad de casos de prueba
1. Requerimiento con rango de valores
	- ej. La edad comprendida va desde los 18 a los 60 años
		18     <=   años   <=   60
		1clase  1 clase eq val    1clase
		no valida                      no valida
2. Requerimiento conjunto de valores
	- ej. se tiene vehículos: moto, carro, camion. 
		- Si es una moto paga peaje de 3bs. 
		- Si es un auto paga peaje de 5bs. 
		- Si es un camión paga peaje de 10bs. 
3. Requerimiento Lógico. 
	- Se introduce el apellido de casada, puede estar en blanco. 
		- 1 clase válida. 
		- 1 clase válida si no está en blanco 
		Válida: caracteres. 
		No valida: números 

**Pruebas con tablas de decisión (grafo causa-efecto)**