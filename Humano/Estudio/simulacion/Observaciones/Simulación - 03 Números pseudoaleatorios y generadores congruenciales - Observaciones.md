---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: observaciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Tema 2.md"]
tags: [dos-cerebros, ia, observaciones, simulacion]
---
# Simulación de Sistemas · 03 Números pseudoaleatorios y generadores congruenciales · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 03 Números pseudoaleatorios y generadores congruenciales|Apunte]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Soluciones|Soluciones]]

## Ideas clave
- Los números **pseudoaleatorios** se generan con un algoritmo determinista, pero se comportan como uniformes e independientes en [0, 1). Son reproducibles con la misma semilla.
- **Congruencial mixto:** `X(n+1) = (a·X(n) + c) mod m`, `R(n) = X(n)/m`. Periodo completo `m` si (Hull–Dobell): `c` y `m` primos entre sí; todo primo que divide a `m` divide a `a − 1`; si `4 | m`, entonces `4 | (a − 1)`.
- **Multiplicativo:** `c = 0`. Con `m = 10ᵈ`: semilla impar y no múltiplo de 5, `a = 200t ± p` con `p` de la lista de clase. Con `m = 2ᵏ`: semilla impar, `a = 8t ± 3`, periodo `m/4`.
- Un buen generador tiene periodo largo, es uniforme, independiente, rápido y reproducible.

## Confusiones y errores frecuentes
- Llamar a `a` «constante aditiva» en el multiplicativo (corrección ya señalada en el apunte: es la multiplicativa).
- Dividir `X(n)` entre `m − 1` en lugar de `m`.
- Usar semilla 0 en el multiplicativo (se queda en 0 para siempre).

## Lo que el original deja flojo
Las condiciones del multiplicativo vienen de fotos de pizarra; la IA leyó dos y reconstruyó el resto. Contrasta la lista de valores de `p` con tu cuaderno.

## Conexiones
- Tema 04: se prueba que los números generados sean uniformes e independientes.
- Tema 05: a partir de ellos se generan otras distribuciones.

## Autoevaluación rápida
1. Enuncia las tres condiciones de Hull–Dobell.
2. ¿Por qué el multiplicativo no alcanza periodo `m`?
3. ¿Qué ventaja tiene que el generador sea reproducible?

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Tema 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
