---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: observaciones
ejecucion: 20261120T181713-4db93456
fuentes: ["Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación..md", "Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación.md", "Humano/Materias/Simulación de sistemas/Fundamentos de la simulación.md", "Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias.md", "Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2.md", "Humano/Materias/Simulación de sistemas/Tema 2.md", "Humano/Materias/Simulación de sistemas/Tema 3.md"]
tags: [dos-cerebros, ia, observaciones]
---
# Simulación de Sistemas: observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/simulacion/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/simulacion/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/simulacion/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/simulacion/Soluciones/curso-integrado|Soluciones]]

## Límite visual principal
Las fórmulas centrales están en 19 fotografías dentro de la carpeta images. Todo lo que este paquete presenta como fórmula de generadores, chi-cuadrado, series y métodos de generación es **Propuesta de IA pendiente de contrastar** con esas fotos.

## Erratas probables
- «Independencia e **informalidad**» → **uniformidad**.
- «Los generadores más importantes son **concurrentes**» → **congruenciales**.
- «sistema **parametrisante**» → probablemente «parametrizable».
- «estado **transiente**» → término usual «transitorio».

## Observaciones de contenido
- El generador mixto y sus tres condiciones están bien ilustrados con a=5, c=7, m=8 (verificado aritméticamente).
- En la prueba de series la FE se escribe «n-1/k^2»: debe leerse `(n−1)/k²`.
- La consigna de la hoja rayada con alfiler no está explicada; se interpreta como aguja de Buffon (propuesta).
- «Prueba de la normal» lista «promedios / uniformidad» sin desarrollo.

## Pautas
1. Transcribir las fotografías a la nota o añadir un comentario con las fórmulas y regenerar.
2. Practicar a mano un generador mixto y comprobar periodo completo.
3. Resolver una prueba chi-cuadrado con 10 a 20 números y tabla χ².
4. Implementar en Python el cálculo de π por Monte Carlo para conectar con el módulo 2.

## Fuentes registradas

- [[Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación.]]
- [[Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación]]
- [[Humano/Materias/Simulación de sistemas/Fundamentos de la simulación]]
- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]]
- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2]]
- [[Humano/Materias/Simulación de sistemas/Tema 2]]
- [[Humano/Materias/Simulación de sistemas/Tema 3]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
