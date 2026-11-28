---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 04 Pruebas de caja blanca y complejidad ciclomática

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 04 Pruebas de caja blanca y complejidad ciclomática - Soluciones|Soluciones]]

## Caja blanca (de cristal)
Se diseñan los casos **mirando el código**. Requiere conocimiento técnico del lenguaje, del software base y de herramientas de prueba.

**Criterios de cobertura** (de menor a mayor exigencia):

| Cobertura | Exige | ➕ Ejemplo con `if (a > 0 && b > 0)` |
|---|---|---|
| De sentencias | ejecutar cada línea al menos una vez | un caso que entre al `if` |
| De decisiones (ramas) | cada decisión verdadera y falsa | un caso verdadero y uno falso |
| De condiciones | cada condición simple verdadera y falsa | a>0 V/F y b>0 V/F |
| De caminos | todos los caminos independientes | tantos como V(G) |

Lema de clase: **mínima cantidad de casos con la máxima probabilidad de encontrar errores**; probar cada decisión.

## Complejidad ciclomática de McCabe
Un programa complejo es **difícil de mantener y probar**. McCabe propone medir su complejidad con el **grafo de flujo** (nodos = instrucciones o bloques; aristas = flujo de control).

Tres formas de calcular **V(G)**, que deben coincidir:
1. `V(G) = P + 1`, con P = **nodos predicado** (decisiones).
2. `V(G) = A − N + 2` (aristas menos nodos más 2).
3. `V(G) = R`, número de **regiones** del grafo plano **contando la región exterior**.

> [!warning] Corrección
> El apunte escribe `V(G) = #Reg + 1`. Esa fórmula vale si **no** se cuenta la región exterior; contándola, V(G) = número de regiones.

**Interpretación:**

| V(G) | Riesgo ➕ |
|---|---|
| 1–10 | programa simple, bajo riesgo |
| 11–20 | moderado |
| 21–50 | complejo, alto riesgo |
| > 50 | no se puede probar razonablemente |

**Uso en pruebas:** V(G) es el número de **caminos independientes** y, por tanto, el mínimo de casos para cubrirlos. Un **camino independiente** introduce al menos **una arista nueva** no recorrida por los caminos anteriores. Se genera un caso de prueba por camino.

## Ejemplo resuelto ➕
```
1  leer x
2  si x > 0 entonces
3     si x % 2 == 0 entonces imprimir "par"
4     sino imprimir "impar"
5  sino imprimir "no positivo"
6  fin
```
Nodos: leer, d1 (x>0), d2 (par), «par», «impar», «no positivo», fin → N = 7. Aristas: leer→d1, d1→d2, d1→nopos, d2→par, d2→impar, par→fin, impar→fin, nopos→fin → A = 8.
- `P + 1 = 2 + 1 = 3`; `A − N + 2 = 8 − 7 + 2 = 3`; regiones = 3 ✓.

| Camino | Caso | Esperado |
|---|---|---|
| 1-2-3-6 | x = 4 | «par» |
| 1-2-4-6 | x = 3 | «impar» |
| 1-2-5-6 | x = −1 | «no positivo» |

## Ejemplo con ciclo ➕
```
mientras i < n:        // decisión 1
   si a[i] > max:      // decisión 2
      max = a[i]
   i = i + 1
```
P = 2 → V(G) = 3: no entrar al ciclo (n = 0), entrar sin actualizar max, entrar actualizando max.

## Tabla de casos
Para cada camino: identificador, entradas, salida esperada, salida real, resultado (pasa/falla). El ejemplo de las diapositivas de clase tenía V(G) = 4.

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
