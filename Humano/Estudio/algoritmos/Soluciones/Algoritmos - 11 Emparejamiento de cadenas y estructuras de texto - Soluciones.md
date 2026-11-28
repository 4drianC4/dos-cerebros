---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Teoria/10.2 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 11 Emparejamiento de cadenas y estructuras de texto · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Práctica|Práctica]]

### Solución P1
`(n − m + 1)·m = 991 · 10 = 9910`. Peor caso: `T = aaaa…a`, `P = aaaaaaaaab` (o todo `a`): en cada desplazamiento se comparan los `m` caracteres.

### Solución P2

| i | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| P | a | b | a | b | a | c | a |
| π | 0 | 0 | 1 | 2 | 3 | 0 | 1 |
Por ejemplo, `π[5] = 3` porque `aba` es prefijo y sufijo propio de `ababa`.

### Solución P3
`31415 mod 13 = 7` (13·2416 = 31408). `67399 mod 13` también da 7 (13·5184 = 67392), pero `67399 ≠ 31415`: es una **coincidencia espuria**. Por eso, cuando los hashes coinciden, se comparan los caracteres.

### Solución P4
**3**: `c a s a` → `c a l l e`: sustituir `s→l`, sustituir `a→l`, insertar `e`. No puede ser menos: la subsecuencia común más larga es `ca` (2), y hacen falta al menos `5 − 2 = 3` operaciones.

### Solución P5
El índice sobre el texto **nunca retrocede**. Cada fallo reduce el índice del patrón `q` (por `q := π[q]`), y `q` solo aumenta 1 por cada avance en el texto. Como no puede disminuir más de lo que aumentó, el total de pasos es `O(n)`. El preprocesamiento de `π` es `O(m)` por el mismo argumento.

### Solución P6
**Trie:** muchas palabras (diccionario), búsqueda de prefijos, autocompletado. **Árbol de sufijos:** un texto fijo sobre el que se harán muchas consultas de subcadenas (cada consulta `O(m)` tras construir en `O(n)`).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Teoria/10.2 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
