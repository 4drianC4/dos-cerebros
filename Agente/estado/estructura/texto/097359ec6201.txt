# Lenguajes de programación
## Mercury
es un lenguaje de programación funcional y lógico...
## OZ

## Visual Prolog

## Datalog

![[LenguajesDeProgramacion.excalidraw|1000]]
# Para qué sirven los LP Lógicos?
1. Sistemas expertos: si a>b y b>c => a>c
2. Sistemas de diagnóstico
3. Sistemas de planificación
4. Sistemas de procesamiento de lenguaje natural
# Ejemplos de software comercial desarrollando en Prolog

# Características de los lenguajes de programación lógica
## Hechos
Son proposiciones simples que son verdaderas o falsas, ejemplos:
- mujer (Ana).
- ave (gallina).
- varon (Juan).
- pareja (x,y) :- mujer (x), varon(y).
- pareja (x,y) :- varon (x), mujer(y).
------
## Consultas (apartado de consultas en prolog)
? -pareja(ana,X).
X = Juan
Yes
?-
## Reglas

Reglas definen cómo se relacionan los hechos para inferir nuevas proposiciones

------
Los programas se escriben de forma declarativa, se describe lo que se desea obtener en lugar de cómo obtenerlo
# La lógica proposicional
## Conceptos fundamentales
