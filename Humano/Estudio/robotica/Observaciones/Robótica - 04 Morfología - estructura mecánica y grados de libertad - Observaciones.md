---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: observaciones
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, observaciones, robotica]
---
# Robótica · 04 Morfología - estructura mecánica y grados de libertad · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 04 Morfología - estructura mecánica y grados de libertad|Apunte]] · [[Humano/Estudio/robotica/Practicas/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Soluciones|Soluciones]]

## Ideas clave
- Elementos: estructura mecánica (eslabones y articulaciones), transmisiones y reductores, actuadores, sensores, elemento terminal y sistema de control.
- Articulaciones: **rotacionales (R)** y **prismáticas (P)**, cada una aporta normalmente **un grado de libertad**.
- **Grados de libertad (GDL):** movimientos independientes. Para posicionar y orientar libremente en el espacio hacen falta **6** (3 de posición + 3 de orientación).
- Configuraciones según las tres primeras articulaciones: **cartesiana** (PPP), **cilíndrica** (RPP), **polar o esférica** (RRP), **SCARA** (RRP con ejes verticales paralelos), **angular o antropomórfica** (RRR). Cada una tiene un volumen de trabajo característico.
- **Cinemática directa:** de los ángulos a la posición del efector. **Inversa:** de la posición deseada a los ángulos (puede tener varias soluciones o ninguna).
- Características: carga útil, alcance, **precisión**, **repetibilidad**, velocidad.

## Confusiones y errores frecuentes
- Confundir precisión (cuán cerca llega del punto pedido) con repetibilidad (cuán igual repite el mismo punto).
- Contar la pinza como grado de libertad del brazo.
- Creer que más GDL siempre es mejor (más costo, control más complejo, redundancia).

## Lo que el original deja flojo
Las configuraciones, la cinemática y las características las añadió el apunte. La práctica incluye un cálculo de cinemática directa.

## Conexiones
- Tema 05: actuadores de cada articulación. Tema 07: control de posición.

## Autoevaluación rápida
1. ¿Cuántos GDL hacen falta para posicionar y orientar un objeto en el espacio?
2. ¿Qué configuración tiene un robot RRP con ejes verticales paralelos?
3. ¿Qué diferencia hay entre precisión y repetibilidad?

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
