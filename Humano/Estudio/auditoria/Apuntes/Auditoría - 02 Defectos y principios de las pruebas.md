---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 02 Defectos y principios de las pruebas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 02 Defectos y principios de las pruebas - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 02 Defectos y principios de las pruebas - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 02 Defectos y principios de las pruebas - Soluciones|Soluciones]]

## Defecto, falta y falla
Terminología usada en clase:

| Término | Significado en clase |
|---|---|
| **Defecto** | comportamientos no deseados del sistema |
| **Falta** | error dentro del **código** que causa un fallo |
| **Falla** | desviación que **observa el usuario final** al usar el sistema |
| Error (para el usuario) | diferencia entre el resultado real y el esperado |

➕ Terminología **ISTQB** (la más usada en la industria y en certificaciones):
**error** (equivocación humana) → produce un **defecto** (*bug*, falta en el código o documento) → que al ejecutarse puede causar una **falla** (comportamiento incorrecto observable).
Ejemplo: el programador confunde `<` con `<=` (error) → el código queda con la condición mal (defecto) → el sistema rechaza al cliente de 18 años (falla).

## Prueba de software
Verificar que los **resultados reales concuerden con los esperados**. El **testing** es un proceso de análisis que busca y trata errores.
➕ **Verificación** («¿construimos el producto correctamente?», contra la especificación) frente a **validación** («¿construimos el producto correcto?», contra las necesidades del usuario).

## Por qué probar
El software está en todas partes y es muy probable que tenga errores. En los **sistemas críticos** (aviación, medicina, banca) un fallo provoca pérdidas graves.
➕ Casos célebres: Ariane 5 (1996, desbordamiento al convertir un número de 64 a 16 bits), Therac-25 (sobredosis de radiación por una condición de carrera), Mars Climate Orbiter (1999, mezcla de unidades inglesas y métricas).

## Los siete principios de las pruebas (ISTQB)
1. **Las pruebas muestran la presencia de defectos, no su ausencia.** Aplicar distintos tipos de prueba en distintas partes del proceso y del producto.
2. **Probar exhaustivamente es imposible.** Un flujo con muchas decisiones tiene demasiados caminos; los requisitos no funcionales son difíciles de cubrir. Se prioriza por riesgo.
3. **Probar temprano** ahorra: corregir un defecto en fases tempranas cuesta mucho menos (➕ en requisitos puede ser decenas de veces más barato que en producción).
4. **Agrupación de defectos:** los defectos «vienen en pandilla»; unos pocos módulos concentran la mayoría (➕ regla de Pareto 80/20). Si se encuentra uno, probablemente hay más cerca.
5. **Paradoja del pesticida:** repetir las mismas pruebas deja de encontrar defectos nuevos; hay que revisar y ampliar el plan continuamente. Es sospechoso tanto no encontrar defectos como encontrar demasiados.
6. ➕ **Falacia de la ausencia de errores:** un sistema sin defectos conocidos puede ser inútil si no cumple las necesidades del usuario.
7. **Las pruebas dependen del contexto:** no se prueba igual un videojuego que un marcapasos. Priorizar las funcionalidades de mayor uso y riesgo.

> [!warning] Corrección
> En el apunte la lista salta del 5 al 7: falta el principio 6, la **falacia de la ausencia de errores**.

## Tarea de clase
Investigar el impacto social de la inteligencia artificial: un ejemplo actual de por qué la **evaluación** de sistemas (sesgos, seguridad, fiabilidad) importa más allá del código.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
