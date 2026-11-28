## Resolución completa de `misterio`

### Costos por línea

```c
int misterio(int ini, int fin, int[] col) {
    int res, mitad;              // 0
    if (ini == fin)              // T_exp = 3 (lee ini, fin, op ==)
        res = col[ini];          // 1
    else {
        mitad = (ini+fin)/2;     // 5
        res = min(misterio(...), misterio(...));  // 1 + T(n/2) + T(n/2)
    }
    return res;                  // 1
}
```

### Recurrencia

**Caso base** (`ini == fin`): $3 + 1 + 1 = 5 \Rightarrow \Theta(1)$

**Caso recursivo:** $$T(n) = 3 + 5 + 2\cdot T\left(\frac{n}{2}\right) + 1 + 1 = 2\cdot T\left(\frac{n}{2}\right) + 10$$

$$\boxed{T(n) = \begin{cases} \Theta(1) & n \leq 1 \ 2\cdot T\left(\dfrac{n}{2}\right) + 10 & n > 1 \end{cases}}$$

---

## Método de Sustitución

Partimos de $T(n) = 2\cdot T!\left(\frac{n}{2}\right) + 10$. Sustituyo $T!\left(\frac{n}{2}\right)$ por su propia definición:

$$T(n) = 2\left[2\cdot T\left(\frac{n}{4}\right) + 10\right] + 10 = 2^2\cdot T\left(\frac{n}{2^2}\right) + 2\cdot10 + 10 \tag{2}$$

$$= 2^2\left[2\cdot T\left(\frac{n}{2^3}\right)+10\right]+30 = 2^3\cdot T\left(\frac{n}{2^3}\right) + 4\cdot10 + 2\cdot10 + 10 \tag{3}$$

Veo el patrón: los 10 se acumulan como $10(1 + 2 + 4 + \cdots + 2^{k-1}) = 10(2^k - 1)$

$$T(n) = 2^k \cdot T\left(\frac{n}{2^k}\right) + 10(2^k - 1) \tag{k}$$

**Paro** cuando $\frac{n}{2^k} = 1 \Rightarrow k = \log_2 n$:

$$T(n) = 2^{\log_2 n} \cdot \Theta(1) + 10(2^{\log_2 n} - 1)$$

$$= n \cdot \Theta(1) + 10(n - 1)$$

$$= n (5) + 10(n - 1)$$

$$= 5n + 10n - 10 = 15n - 10$$

$$\boxed{T(n) = 15n - 10 = \mathcal{O}(n)}$$

---

## Teorema Maestro

Con $a=2$, $b=2$, $f(n)=10=\Theta(n^0)$:

$$\log_b a = \log_2 2 = 1$$

$f(n) = n^0$ con $c=0 < 1 = \log_b a$ → **Caso 1**:

$$\boxed{T(n) = \Theta(n^{\log_2 2}) = \Theta(n)}$$

Ambos coinciden ✅