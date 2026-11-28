---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, apunte, robotica]
---
# Robótica · 04 Morfología - estructura mecánica y grados de libertad

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 04 Morfología - estructura mecánica y grados de libertad - Soluciones|Soluciones]]

## Elementos de un robot
Un robot tiene: **estructura mecánica**, **transmisiones y reductores**, **actuadores** (tema 05), **sensores** (tema 06), **elementos terminales** (tema 07) y un **sistema de control**.

## Estructura mecánica
Una cadena de **eslabones** unidos por **articulaciones** que permiten el movimiento:
- **Lineal (prismática, P):** un eslabón **se desliza** sobre un eje solidario al anterior.
- **Rotacional (R):** un eslabón **gira** alrededor de un eje solidario al anterior.
➕ Otras: cilíndrica (giro y deslizamiento sobre el mismo eje), esférica o rótula (tres giros), planar.

Analogía con el cuerpo humano: cintura, hombro, brazo, codo, antebrazo, muñeca, mano y dedos.

## Grados de libertad (GDL)
Cada **coordenada independiente** necesaria para describir el estado del mecanismo. Un cuerpo libre en el espacio tiene **6 GDL**:
- **3 de traslación:** arriba/abajo, izquierda/derecha, adelante/atrás.
- **3 de rotación:** cabeceo (*pitch*), guiñada (*yaw*) y alabeo (*roll*).

➕ Para **posicionar y orientar** la herramienta de forma arbitraria se necesitan **6 GDL** (3 para la posición de la muñeca y 3 para la orientación). Con más de 6 el robot es **redundante** (puede esquivar obstáculos con el «codo», como el brazo humano de 7 GDL).

## ➕ Configuraciones clásicas (según las tres primeras articulaciones)

| Configuración | Articulaciones | Volumen de trabajo | Uso típico |
|---|---|---|---|
| Cartesiana | PPP | prisma | pórticos, impresión 3D, paletizado |
| Cilíndrica | RPP | cilindro | ensamblaje, máquinas herramienta |
| Polar o esférica | RRP | esfera | soldadura por puntos (antiguo) |
| Angular o antropomórfica | RRR | esfera irregular | soldadura, pintura (la más común) |
| SCARA | RRP con ejes verticales | cilindro | ensamblaje rápido de electrónica |
| Paralela (delta) | varias cadenas cerradas | pequeño | *pick and place* muy rápido |

## ➕ Conceptos de cinemática
- **Cinemática directa:** dados los ángulos o desplazamientos de las articulaciones, calcular la posición y orientación del extremo.
- **Cinemática inversa:** dada la posición deseada del extremo, calcular las articulaciones (puede tener varias soluciones o ninguna).
- Ejemplo plano con dos eslabones de longitudes L1, L2 y ángulos θ1, θ2:
  `x = L1 cos θ1 + L2 cos(θ1 + θ2)`, `y = L1 sin θ1 + L2 sin(θ1 + θ2)`.
  Con L1 = L2 = 1, θ1 = 90°, θ2 = −90°: x = 1, y = 1.
- La representación estándar para cadenas de eslabones es **Denavit–Hartenberg** (cuatro parámetros por articulación).

## ➕ Características de un robot industrial
Número de GDL, **volumen de trabajo**, **capacidad de carga**, **velocidad**, **precisión** (qué tan cerca llega al punto pedido) y **repetibilidad** (qué tan igual repite el mismo punto; en industria suele ser de centésimas de milímetro).

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
