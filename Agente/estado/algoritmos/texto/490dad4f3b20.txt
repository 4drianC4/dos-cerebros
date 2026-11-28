## Análisis de `void prueba(int n)`

```
void prueba(int n){
	int i, j, a; → 0 (declaración)
	i = 0; → 1
	a = 0; → 1
	while(i < n){ ← while externo
		j = i; → 1
		while(j < n){ ← while interno
			a = a * 2; → 3
			j++; → 3
		}
	a = a + 1; → 3
	i++; → 3
	}
}
```

### Instrucciones previas al `while` externo:

- `int i, j, a;` → 0
- `i = 0;` → 1
- `a = 0;` → 1

---

### 🔷 While interno: `while(j < n)`

**Tabla de valores** (`j` empieza en `i`, incrementa en 1):

|j|j < n|#|
|---|---|---|
|$i$|✓|1|
|$i+1$|✓|2|
|...|...|...|
|$n-1$|✓|k|
|$n$|F|—|

**Despejando k:** $i + k = n \implies k = n - i$

**Cuerpo del while interno:**

- `a = a * 2;` → 3
- `j++;` → equivale a `j = j + 1`: lectura de `j` (1) + operación `+1` (1 + 1 literal) → **3** (lectura `j` + operación + literal `1`)

$$T_{cuerpo_interno} = 3 + 3 = 6$$

**Aplicando fórmula del while:**

$$T_{interno} = (k+1) \cdot T_{exp} + k \cdot T_{cuerpo}$$

$$= (n - i + 1) \cdot 3 + (n - i) \cdot 6$$

$$= 3n - 3i + 3 + 6n - 6i$$

$$= 9n - 9i + 3$$

---

### 🔷 While externo: `while(i < n)`

**Tabla de valores** (`i` empieza en 0):

|i|i < n|#|
|---|---|---|
|$0$|✓|1|
|$1$|✓|2|
|...|...|...|
|$n-1$|✓|k|
|$n$|F|—|

**Despejando k:** $k = n$

**Cuerpo del while externo:**

- `j = i;` → 1
- $T_{interno}$ → $(9n - 9i + 3)$
- `a = a + 1;` → 3
- `i++;` → 3

$$T_{cuerpo_externo} = 1 + (9n - 9i + 3) + 3 + 3 = 9n - 9i + 10$$

**Aplicando fórmula del while externo:**

$$T_{externo} = (k+1) \cdot T_{exp} + \sum_{i=0}^{n-1}(9n - 9i + 10)$$

$$= (n+1) \cdot 3 + \sum_{i=0}^{n-1}(9n - 9i + 10)$$

Expandiendo la sumatoria (va de $i=0$ a $n-1$):

$$\sum_{i=0}^{n-1}(9n + 10) - 9\sum_{i=0}^{n-1} i$$

$$= n(9n + 10) - 9 \cdot \frac{(n-1)n}{2}$$

$$= 9n^2 + 10n - \frac{9n^2 - 9n}{2}$$

$$= \frac{18n^2 + 20n - 9n^2 + 9n}{2} = \frac{9n^2 + 29n}{2}$$

---

### 🔷 Total:

$$T(n) = 0 + 1 + 1 + 3(n+1) + \frac{9n^2 + 29n}{2}$$

$$= 2 + 3n + 3 + \frac{9n^2 + 29n}{2}$$

$$= \frac{9n^2 + 29n}{2} + 3n + 5$$

$$= \frac{9n^2 + 29n + 6n + 10}{2} = \frac{9n^2 + 35n + 10}{2}$$

$$\boxed{T(n) = \frac{9n^2 + 35n + 10}{2} = \mathcal{O}(n^2)}$$