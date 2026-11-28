---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: observaciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias.md"]
tags: [dos-cerebros, ia, observaciones, simulacion]
---
# Simulación de Sistemas · 05 Generación de variables aleatorias · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 05 Generación de variables aleatorias|Apunte]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 05 Generación de variables aleatorias - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones|Soluciones]]

## Ideas clave
- A partir de números uniformes `R ∈ [0, 1)` se generan variables con otras distribuciones.
- **Transformada inversa:** si `F` es la función de distribución acumulada, `X = F⁻¹(R)`. Ejemplos: uniforme `X = a + (b − a)R`; exponencial `X = −ln(1 − R)/λ` (o `−ln(R)/λ`). Para discretas, se busca el primer valor cuya acumulada supera `R`.
- **Rechazo:** generar un candidato y aceptarlo con probabilidad `f(x)/(M·g(x))`; sirve cuando `F⁻¹` no tiene fórmula cerrada.
- **Composición:** si `f` es una mezcla `Σ pᵢ fᵢ`, elegir la componente `i` con probabilidad `pᵢ` y generar de `fᵢ`.
- Otras: convolución (sumas: Erlang como suma de exponenciales; normal aproximada sumando 12 uniformes) y Box-Muller para la normal.

## Confusiones y errores frecuentes
- Olvidar el signo negativo en la exponencial.
- Confundir `λ` (tasa) con `1/λ` (media).
- En el rechazo, usar un `M` menor que el máximo de `f/g` (se generan valores incorrectos).

## Lo que el original deja flojo
La transformada inversa y el rechazo los desarrolló el apunte con fórmulas; verifica los ejemplos con tu cuaderno.

## Conexiones
- Tema 03: fuente de los `R`. Tema 06: llegadas y servicios exponenciales en colas.

## Autoevaluación rápida
1. ¿Qué fórmula genera una exponencial con la transformada inversa?
2. ¿Cuándo conviene el método de rechazo?
3. ¿Cómo se genera una variable discreta con la transformada inversa?

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
