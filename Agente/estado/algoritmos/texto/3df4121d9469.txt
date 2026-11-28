
---

### 🔷 El algoritmo

```
int mis(int n) {
    int res;                    → 0 (solo declaración)
    while (n < m) {
        for (i = 1; i < n; i++)
            res = res * i;      → 3
        n = n * 2;              → 3
    }
    return res;                 → 1 (solo lectura de res)
}
```

---

### 🔷 Tabla del `while` (columna derecha)

|n|n < m|#|
|---|---|---|
|n|✓|1|
|2n|✓|2|
|4n|✓|3|
|8n|✓|4|
|16n|✓|5|
|$2^k n$|✓|k|
|$2^k n$|F|—|

**Condición de salida:** $2^k n = m \implies 2^k = \frac{m}{n} \implies \boxed{k = \log_2\frac{m}{n}}$

---

### ✅ Tu pregunta: ¿es correcto cambiar `i < n` por `valorFin = n-1`?

**Sí, es correcto.** `i < n` es equivalente a `i <= n-1`, por tanto:

- $V_{ini} = 1$
- $V_{fin} = n - 1$
- $k = 1$

$$\frac{V_{fin} - V_{ini}}{k} = \frac{(n-1) - 1}{1} = n - 2$$

---

### 🔷 Cálculo del `for`

$$T_{for} = (n-2) + 2 + (n-2+1) \cdot 3$$

$$= n + (n-1) \cdot 3 = n + 3n - 3 = 4n - 3$$

---

### 🔷 Cuerpo del `while`

$$T_{cuerpo_while} = T_{for} + 3 = (4n - 3) + 3 = 4n$$

Coincide con lo del pizarrón ✅ (el pizarrón muestra `4n` como cuerpo del while)

---

### 🔷 Aplicando fórmula del `while`

Con $T_{exp} = 3$ (dos lecturas `n`, `m` + operación `<`) y $k = \log_2\frac{m}{n}$:

$$T_{while} = (k+1) \cdot T_{exp} + k \cdot T_{cuerpo}$$

$$= \left(\log_2\frac{m}{n} + 1\right) \cdot 3 + \log_2\frac{m}{n} \cdot 4n$$

$$= 3\left(\log_2\frac{m}{n} + 1\right) + 4n\log_2\frac{m}{n}$$

---

### 🔷 Pero como `n` se duplica en cada iteración del `while`...

El `for` usa `n` diferente en cada vuelta (`n, 2n, 4n, ...`), entonces la sumatoria real es:

$$T = 3\left(\log_2\frac{m}{n}+1\right) + \sum_{i=0}^{\log_2\frac{m}{n}-1}(4 \cdot 2^i \cdot n) + 1$$

$$= 3\left(\log_2\frac{m}{n}+1\right) + 4n\sum_{i=0}^{\log_2\frac{m}{n}-1} 2^i + 1$$

Usando $\sum_{i=0}^{k-1} 2^i = 2^k - 1$:

$$= 3\left(\log_2\frac{m}{n}+1\right) + 4n\left(2^{\log_2\frac{m}{n}} - 1\right) + 1$$

$$= 3\left(\log_2\frac{m}{n}+1\right) + 4n\left(\frac{m}{n} - 1\right) + 1$$

$$\boxed{T(n) = 3\left(\log_2\frac{m}{n}+1\right) + 4(m - n) + 1 = \mathcal{O}(m)}$$



---
## ¿Por qué la complejidad es O(m)?

Mirando el resultado final:

$$T(n) = 3\log_2\frac{m}{n} + 4m - 4n + 4$$

El término dominante es **4m**, que crece mucho más rápido que $\log_2\frac{m}{n}$ y que $4n$ (que además se resta). Entonces el comportamiento del algoritmo está gobernado por **m**, no por **n**.

Intuitivamente tiene sentido: **el while sigue ejecutándose hasta que n alcanza m**. No importa cuánto valga n al inicio, el trabajo total depende de qué tan lejos está m. Si m es enorme, hay muchísimas iteraciones y mucho trabajo acumulado.

---

## ¿De dónde sale $\sum_{i=0}^{k-1} 2^i = 2^k - 1$?

Es la **suma de una serie geométrica**. Una serie geométrica tiene la forma:

$$\sum_{i=0}^{k-1} r^i = 1 + r + r^2 + r^3 + \cdots + r^{k-1}$$

La fórmula cerrada general es:

$$\sum_{i=0}^{k-1} r^i = \frac{r^k - 1}{r - 1}$$

En nuestro caso $r = 2$:

$$\sum_{i=0}^{k-1} 2^i = \frac{2^k - 1}{2 - 1} = \frac{2^k - 1}{1} = 2^k - 1$$

### Verificación concreta con k = 4:

$$1 + 2 + 4 + 8 = 15 = 2^4 - 1 \checkmark$$

### Por qué aparece en nuestro problema

Porque en cada iteración del while, `n` se duplica, entonces el for trabaja con:

$$n,\ 2n,\ 4n,\ 8n,\ \ldots,\ 2^{k-1}n$$

Al sumar todo el trabajo:

$$4n + 4(2n) + 4(4n) + \cdots + 4(2^{k-1}n) = 4n(1 + 2 + 4 + \cdots + 2^{k-1}) = 4n(2^k - 1)$$