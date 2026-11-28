# Introducción
Un lenguaje de programación funcional se basa en funciones, las funciones tienen parámetros de entrada y resuelven un resultado.
* Concepción uniforme de los programas como Funciones(parámetros de entrada -> devuelven un resultado)
* El trato de las funciones como si fueran datos Las funciones son valores de primera clase, lo que dice que las funciones pueden ser parámetros o resultados que devuelve la función.
* Limitación de efectos colaterales, el programador no se preocupa y no usa del almacén como fuese en un lenguaje de programación imperativo, los efectos colaterales no existen.
* Tienen flexibilidad, es conciso en su notacion y su Semántica es sencilla 
		función parámetros = expresión
El programa puede ser ineficiente al momento de ejecutar
# Conceptos clave
* Expresiones, su propósito es calcular nuevos valores a partir de otros.
* Funciones
* Polimorfismo paramétrico
		como ser: id x = x. función actúa con una familia de tipos
* Abstracción de datos
* Orden de evaluación floja.
# Características de la programación funcional
1. El elemento clave son las *funciones parametrizadas*, con valores de entrada y salida.
2. No existen variables ni asignaciones, las variables son reemplazadas por parámetros.
3. No existen ciclos, se usan *llamadas recursivas*
4. El valor de una función depende solo del valor de sus parámetros y no de la trayectoria de ejecución
5. Las funciones son valores de la primera clase
# Ventaja y desventaja

| Ventajas                                       | Desventajas                                          |
| ---------------------------------------------- | ---------------------------------------------------- |
| código más fácil de probar y razonar           | Curva de aprendizaje elevada                         |
| Evita errores comunes de mutabilidad           | Menor disponibilidad de bibliotecas en algunos casos |
| Se adapta bien a la concurrencia y paralelismo | difícil de depurar en algunos lenguajes              |
| favorece la composición de funciones           | Menor adopción en la industria tradicional           |

# Programación imperativa - Programación funcional
![[Programación imperativa - Programación funcional.excalidraw|1000]]
# Base teórica, Calculo lambda
*Alonzo Church* inventó el lenguaje lambda el cual es un lenguaje para la computación, con fundamentos teóricos Cálculo lambda aplicando Recursividad. Es un formalismo para expresar el computo por medio de funciones, similar a la forma en la que una *máquina de Turing* es un formalismo para expresar el cómputo mediante una computadora 
## Calculo lambda 
* es un lenguaje pensado para trabajar con funciones.
* Es universal en el sentido de que cualquier función computable puede ser evaluada y expresada usando este formalismo.
* Enfatiza el uso de las reglas de transformación y no se preocupa por la maquina donde se implementa, se relaciona más al software que al hardware.
* El concepto central del cálculo es la *Expresión*
## Sintaxis de calculo lambda
![[Pasted image 20251120212203.png]]
El cálculo lambda fue empleado como fundamento conceptual de los lenguajes de programación, aportando:
* Una sintaxis básica
* Una semántica para el concepto de función como proceso de transformación de argumentos en resultados
* Un medio para definir primitivas de programación
## Ejemplos de abstracciones
![[AplicacionDeFuncionesLambda.excalidraw|1000]]
# Ocurrencia de un termino
![[OcurrenciaDeUnTermino.excalidraw|1000]]
# Reducción de expresiones y forma normal
La evaluación de una expresión se entiende como la aplicación de una función a determinados argumentos, Esto se denomina *REDEX*.
Una *forma normal*, es un termino que no contiene ningún REDEX. La forma normal de un termino es única y no todos los métodos de reducción garantizan encontrar la forma normal de un termino.
# Operaciones Lambda
## Renombre α
La operación de cambiar una ocurrencia de la expresión lambda $λv.e por λv'.(e/v -> v')$ donde $v' ∉ FV(e) - {v}$ se llama renombre o cambio de variable ligada.
Si e' se obtiene a partir de e por 0 o más renombres de ocurrencias de subfrases, se dice que e α convierte a e'.
Se dice que e y e' son α-equivalentes y se escribe $e ≡ e'$.
## Reducción β
Una expresión de la forma $(λv.e) e'$ se llama REDEX.
Es la aplicación de una función $(λv.e)$ a su argumento e', debe calcularse reemplazando las ocurrencias libres de v en e por e', es decir: $(e/v- >e’)$
![[ReduccionLambda.excalidraw|1000]]
## Aritmética-Operacione
$pred ≡ λ nfx. n (λgh.h(gf)) (λu.x) (λu.u)$ 
Podemos definir la operación suma entre dos números como: 
$suma = λ mnfx. m f (n f x)$
La resta en el lenguaje lambda calculo es muy sencilla de definir 
$resta = λ mn. n pred m$ 
Sustituyendo la función predecesor que vimos con anterioridad, nos quedaría: 
$Resta = λ mp. p (λ nfx. n (λgh.h(gf)) (λu.x) (λu.u)) m$
# Lógica
![[Logica.excalidraw|1000]]
# Recursividad en cálculo lambda
![[Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw|Recursividad.excalidraw|1000]]
# Machine Learning ML
![[ML.excalidraw|1000]]
# Scheme
![[expresionesLambda.excalidraw|1000]]
