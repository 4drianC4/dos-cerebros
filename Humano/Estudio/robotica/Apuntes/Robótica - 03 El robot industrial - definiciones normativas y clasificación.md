---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 1.md"]
tags: [dos-cerebros, ia, apunte, robotica]
---
# Robótica · 03 El robot industrial - definiciones normativas y clasificación

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 03 El robot industrial - definiciones normativas y clasificación - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 03 El robot industrial - definiciones normativas y clasificación - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 03 El robot industrial - definiciones normativas y clasificación - Soluciones|Soluciones]]

## Por qué cuesta definirlo
Las clasificaciones responden sobre todo al robot **industrial**, y hay diferencias culturales: para el mercado **japonés**, cualquier dispositivo mecánico con articulaciones móviles para manipular ya es un robot; el **euroamericano** es más restrictivo (exige reprogramación y autonomía).

## Definiciones normativas

| Organización | Definición | Qué añade |
|---|---|---|
| **RIA** | manipulador **multifuncional reprogramable** capaz de mover materias, piezas, herramientas o dispositivos especiales según **trayectorias variables** programadas para tareas diversas | base común |
| **ISO** | igual, **con varios grados de libertad** | grados de libertad |
| **AFNOR** (Francia) | distingue **manipulador** (mecanismo de elementos en serie articulados para asir y desplazar objetos, multifuncional, gobernable por un operador) y **robot** (manipulador **automático, servocontrolado, reprogramable, polivalente**, que posiciona y orienta piezas según trayectorias programables; forma de brazo terminado en muñeca) | diferencia manipulador/robot |
| **IFR** (ISO/TR 8373) | máquina de manipulación **automática, reprogramable y multifuncional con tres o más ejes** | mínimo de ejes |

> [!warning] Corrección
> El apunte escribe «iso/tr 83737»; la norma es **ISO/TR 8373** (hoy ISO 8373).

## Clasificación IFR / AFRI
1. **Secuencial:** sigue una secuencia fija de pasos.
2. **De trayectoria controlable:** sigue trayectorias programadas.
3. **Adaptativo:** ajusta su acción con información de sensores.
4. **Telemanipulado:** controlado a distancia por un operador.

## Por generaciones

| Generación | Rasgos |
|---|---|
| 1.ª | repite la tarea programada; **no percibe** el entorno |
| 2.ª | percibe información **limitada** (localiza, clasifica, detecta esfuerzos) y adapta su movimiento |
| 3.ª | programación en **lenguaje natural**; planificación automática de tareas |
| 4.ª | mejores sensores, estrategias de control y análisis; **comprende** su entorno con modelos |
| 5.ª | integra **IA** y modelos de conducta (en desarrollo) |

## Robots de servicio y teleoperados
- **De servicio:** dispositivos electromecánicos móviles o fijos, con uno o varios brazos, controlados por programa, que hacen tareas **no industriales**: salud, educación, hogar, oficina, ambientes peligrosos, espacio.
- **Teleoperados (NASA):** con brazos, sensores y cierta movilidad, **controlados remotamente** por un operador, directamente o mediante computadora (➕ cirugía con el sistema da Vinci, desactivación de explosivos, rovers).

## ➕ Programación de robots industriales
- **Por guiado (enseñanza):** el operador mueve el robot con un *teach pendant* o a mano y se graban los puntos.
- **Textual:** lenguajes del fabricante (KRL de KUKA, RAPID de ABB) o ROS.
- **Fuera de línea:** se programa y simula en una computadora antes de cargarlo.

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 1]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
