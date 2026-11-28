
### 🔷 El algoritmo
```
for ( i = 1 ; i <= n ; i++ )
	for ( j = i ; j <= n x 2 ; j++ )
		res = res + i * j
```
## Análisis detallado del algoritmo

### La fórmula base para cada `for`:

$$T = \left(\frac{V_{fin} - V_{ini}}{k}\right) + 2 + \left(\left(\frac{V_{fin} - V_{ini}}{k}\right) + 1\right) \cdot T_{cuerpo}$$

---

## 🔁 Ciclo interno: `for (j = i ; j <= n×2 ; j++)`

- $V_{ini} = i$, $V_{fin} = 2n$, $k = 1$
- $T_{cuerpo} = 5$

$$\frac{2n - i}{1} = 2n - i$$

$$T_{interno} = (2n - i) + 2 + (2n - i + 1) \cdot 5$$

$$= 2n - i + 2 + 5(2n - i + 1)$$

$$= (2n - i + 2) + 5(2n - i + 1)$$

Esto coincide exactamente con lo del pizarrón ✅

---

## 🔁 Ciclo externo: `for (i = 1 ; i <= n ; i++)`

- $V_{ini} = 1$, $V_{fin} = n$, $k = 1$
- $T_{cuerpo} = T_{interno}$

$$\frac{n - 1}{1} = n - 1$$

$$T_{externo} = (n-1) + 2 + (n-1+1) \cdot T_{interno}$$

$$= n + 1 + n \cdot \left[(2n - i + 2) + 5(2n - i + 1)\right]$$

---

## 📐 Simplificando $T_{interno}$

$$T_{interno} = (2n - i + 2) + 5(2n - i + 1)$$ $$= 2n - i + 2 + 10n - 5i + 5$$ $$= 12n - 6i + 7$$

Entonces:

$$T_{externo} = n + 1 + n \cdot (12n - 6i + 7)$$

Pero como `i` varía del 1 al n, se aplica la sumatoria:

$$T = n + 1 + \sum_{i=1}^{n}(12n - 6i + 7)$$

$$= n + 1 + 12n^2 + 7n - 6 \cdot \frac{n(n+1)}{2}$$

$$= n + 1 + 12n^2 + 7n - 3n(n+1)$$

$$= n + 1 + 12n^2 + 7n - 3n^2 - 3n$$

$$= 9n^2 + 5n + 1$$

---

## ✅ Resultado

$$\boxed{T(n) = 9n^2 + 5n + 1 = \mathcal{O}(n^2)}$$