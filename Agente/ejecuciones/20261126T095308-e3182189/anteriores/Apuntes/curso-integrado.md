---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261120T181713-4db93456
fuentes: ["Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación..md", "Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación.md", "Humano/Materias/Simulación de sistemas/Fundamentos de la simulación.md", "Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias.md", "Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2.md", "Humano/Materias/Simulación de sistemas/Tema 2.md", "Humano/Materias/Simulación de sistemas/Tema 3.md"]
tags: [dos-cerebros, ia, apunte]
---
# Simulación de Sistemas: apunte integrado

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/simulacion/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/simulacion/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/simulacion/Soluciones/curso-integrado|Soluciones]]

## Alcance y procedencia
Siete notas: [[Humano/Materias/Simulación de sistemas/Fundamentos de la simulación]], [[Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación.]], [[Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación]], [[Humano/Materias/Simulación de sistemas/Tema 2]], [[Humano/Materias/Simulación de sistemas/Tema 3]], [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]] y [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2]]. **Diecinueve fotografías de pizarra contienen las fórmulas de los generadores, del estadístico chi-cuadrado y del método de composición; no fueron transcritas.** Las fórmulas que siguen sin cita de fuente son **Propuesta de IA pendiente de contrastar** con esas fotografías.

## 1. Fundamentos
- **Computadora:** máquina electrónica para tratar información; destaca la memoria.
- **Sistema:** conjunto de elementos que da una solución; tiene **estructura y comportamiento**. **Estático:** ambos no cambian. **Dinámico:** cambian.
- **Modelo:** representación de la realidad; **concreto** o **abstracto**.
- **Variables:** **discretas** (conteo) y **continuas** (medida).
- **Simulación de sistemas dinámicos discretos:** permite experimentar con modelos para controlarlos; la simulación es un sistema para la **toma de decisiones** que responde «¿qué pasa si…?». [[Humano/Materias/Simulación de sistemas/Fundamentos de la simulación]]

## 2. Etapas de un proyecto de simulación
1. **Definición del sistema:** elementos, datos asociados, alcance, relaciones.
2. **Colección de datos.**
3. **Modelo de simulación:** representación basada en los datos.
4. **Implementación del modelo.**
5. **Validación.**
6. **Experimentación.**
7. **Interpretación:** constituir resultados para expresar su significado.
8. **Documentación:** manual técnico-usuario y manual del modelo. [[Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación.]]

**Propuesta de IA pendiente de contrastar:** suele distinguirse **verificación** (el programa implementa bien el modelo) de **validación** (el modelo representa bien el sistema real).

## 3. Factores a considerar
- **Lenguajes:** de propósito general o especializados (GPSS, de generaciones anteriores).
- **Variables aleatorias.**
- **Diseño de experimentos.**
- **Tamaño de muestra:** número de corridas; la confianza depende de cuántas veces se ejecuta.
- **Condiciones iniciales:** estado **transitorio** y **estable**. Para tratar el transitorio: identificar el punto estable y descartar observaciones del periodo transitorio, o reducir la parte de transición. [[Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación]]

## 4. Números aleatorios y pseudoaleatorios
La aleatoriedad puede obtenerse midiendo fenómenos fortuitos (requiere equipos para detectarlos y medirlos) o comprando tablas (RAND, de donde vendría «random»). El curso estudia **números pseudoaleatorios**: casi aleatorios, generados por fórmulas recursivas sencillas e implementables, en un entorno controlado. Deben cumplir **independencia** y **uniformidad** (la fuente escribe «informalidad», errata probable). [[Humano/Materias/Simulación de sistemas/Tema 2#Generación de números aleatorios]]

### Generador congruencial mixto
**Propuesta de IA pendiente de contrastar (fórmula en fotografía):** `X(n+1) = (a·X(n) + c) mod m`, con `R(n) = X(n)/m` en [0,1). Semilla X0.

Condiciones de periodo completo (Hull–Dobell), registradas en la fuente con el ejemplo a = 5, c = 7, m = 8:
1. **c y m primos entre sí:** 7 = 7; 8 = 2·2·2 → sin factores comunes ✓.
2. **Todo primo que divide a m divide a a−1:** primo de 8 es 2; a−1 = 4, divisible por 2 ✓.
3. **Si m es múltiplo de 4, a−1 también:** 8 y 4 ✓. [[Humano/Materias/Simulación de sistemas/Tema 2#Generador congruencial mixto]]

**Ejemplo desarrollado (propuesta de IA):** a = 5, c = 7, m = 8, X0 = 4 → 4, 3, 6, 5, 0, 7, 2, 1, 4… periodo 8 (completo). R: 0,375; 0,75; 0,625; 0; 0,875; 0,25; 0,125; 0,5.

### Generador congruencial multiplicativo
**Propuesta de IA pendiente de contrastar:** `X(n+1) = (a·X(n)) mod m` (c = 0). Con m = 2^k el periodo máximo es m/4, con X0 impar y a ≡ 3 o 5 (mod 8). Propiedades exactas en las fotografías.

## 5. Pruebas estadísticas
Se prueban **uniformidad** e **independencia**. Para U(0,1): `f(x) = 1` si 0 ≤ x ≤ 1 (0 en otro caso) y `F(x) = x` en [0,1]. La prueba de promedios usa muestra y población. [[Humano/Materias/Simulación de sistemas/Tema 3]]

### Prueba de frecuencias (chi-cuadrado, uniformidad)
- Frecuencia esperada `FE = n/k` (ejemplo de clase: 10 naranjas en 2 partes = 5). Frecuencia observada `FO(i)`, 1 ≤ i ≤ k.
- Pasos: (1) muestra y tamaño n; (2) FE = n/k; (3) FO por intervalo; (4) estadístico; (5) valor teórico `χ²(α, k−1)`; (6) comparar; (7) concluir.
- **Propuesta de IA (fórmula en fotografía):** `χ²₀ = Σ (FO(i) − FE)² / FE`. Si χ²₀ < χ²(α, k−1), no se rechaza la uniformidad. [[Humano/Materias/Simulación de sistemas/Tema 3]]

### Prueba de series (independencia)
Formar pares ordenados consecutivos (R1,R2), (R2,R3)…; el tamaño es el número de pares, n−1. Dividir el cuadrado unitario en k² celdas; `FE = (n−1)/k²`; contar `FO(ij)` y aplicar chi-cuadrado (grados de libertad k²−1, propuesta de IA). [[Humano/Materias/Simulación de sistemas/Tema 3]]

## 6. Generación de variables aleatorias
**Método de composición (o de mezclas)** para densidades f(x) que se pueden dividir en subáreas:
1. Tener f(x) y dividirla en subáreas.
2. Determinar la subfunción fi(x) de cada subárea.
3. Reexpresar f(x) en términos de fi(x) y sus subáreas (pesos).
4. Generar R1 y R2.
5. Relacionar subfunciones con áreas acumuladas.
6. Con R1 escoger fi(x).
7. A la fi(x) escogida aplicar **transformada inversa** y/o **rechazo**. Repetir. [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]]

**Propuesta de IA pendiente de contrastar:**
- **Transformada inversa:** si F es invertible, `x = F⁻¹(R)`. Ej. exponencial: `x = −(1/λ)·ln(1 − R)`.
- **Rechazo:** generar candidato x y aceptar si `R2 ≤ f(x)/(c·g(x))`.
- **Composición:** `f(x) = Σ pi·fi(x)`; elegir i con R1 según las probabilidades acumuladas pi.

## 7. Aplicaciones (módulo 2)
Cálculo de π por Monte Carlo (determinar si un punto cae en el cuarto de círculo), programas de **colas**, **inventario** e **inversiones**; referencia a «modelos estocásticos» (autor mencionado sin datos completos). [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 2]]

**Propuesta de IA:** π ≈ 4 · (puntos con x² + y² ≤ 1) / (puntos totales), con x, y ~ U(0,1). La consigna «hoja rayada y alfiler» corresponde probablemente al experimento de la **aguja de Buffon**: `π ≈ 2·L·n / (d·cruces)`.

## Información que falta
Fotografías de fórmulas (generadores, propiedades del multiplicativo, estadístico, tablas de series y composición) y desarrollo de colas, inventarios e inversiones.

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
