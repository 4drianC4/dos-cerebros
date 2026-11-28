---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: soluciones
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, soluciones, robotica]
---
# Robótica · 04 Morfología - estructura mecánica y grados de libertad · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 04 Morfología - estructura mecánica y grados de libertad|Apunte]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Práctica|Práctica]]

### Solución P1
a) cartesiana, prisma rectangular · b) cilíndrica, cilindro · c) polar o esférica, porción de esfera · d) SCARA, cilindro (muy rápido en el plano) · e) angular o antropomórfica, esfera irregular (la mayor flexibilidad).

### Solución P2
`x = L₁ cos θ₁ + L₂ cos(θ₁ + θ₂) = cos 30° + cos 90° = 0,866 + 0 = ` **0,866 m**.
`y = L₁ sin θ₁ + L₂ sin(θ₁ + θ₂) = 0,5 + 1 = ` **1,5 m**.

### Solución P3
Llega siempre a unos 2 mm del punto pedido → **poco preciso** (error sistemático de 2 mm). Los puntos están a ±0,1 mm entre sí → **muy repetible**. Una calibración corregiría el error de precisión.

### Solución P4
a) **SCARA**: muy rápida y rígida en el plano vertical, ideal para tomar y colocar.
b) **Angular de 6 GDL**: alcanza muchas orientaciones alrededor de la pieza.
c) **Cartesiana (pórtico)**: gran volumen de trabajo rectangular y alta capacidad de carga.

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
