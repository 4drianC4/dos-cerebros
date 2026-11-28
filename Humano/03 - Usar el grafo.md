---
tags: [dos-cerebros, grafo]
---
# El grafo como navegación de estudio

Inicio: [[Humano/00 - Inicio]].

## Para la demostración

1. Abre el mapa de una materia desde Inicio.
2. Usa el comando **Open local graph / Abrir grafo local** desde la paleta de comandos.
3. Prueba profundidad 1 para ver los recursos inmediatos; profundidad 2 amplía sus relaciones.
4. Haz clic en un apunte y sigue la línea de navegación del tema: observaciones → práctica → soluciones. Consulta sus fuentes cuando tengas una duda.

En el grafo global puedes probar estos filtros:

```text
path:"Humano/Estudio" -path:"Agente"
```

Para ver también fuentes originales de una sola materia:

```text
(path:"Humano/Estudio/algoritmos" OR path:"Humano/Materias/Algoritmos") -path:"Agente"
```

Si el compendio produce demasiadas conexiones, exclúyelo con `-file:"Compendio de fuentes"`.

Cada nota de IA lleva además la etiqueta de su materia (`tag:#robotica`, `tag:#algoritmos`…): úsala para colorear el grafo por materia. Los nombres de archivo empiezan por la materia (`Robótica - 04 Morfología…`), así que el buscador rápido (Ctrl+O) filtra por materia escribiendo su nombre.

Activa **Attachments / Adjuntos** si quieres que aparezcan también PDF e imágenes como nodos.

## Colores sugeridos

Agrega grupos con estas consultas y elige colores diferentes: `tag:#apunte`, `tag:#observaciones`, `tag:#practica`, `tag:#simulacro`, `tag:#soluciones`.

No se modificó tu configuración existente de Obsidian. Los filtros son instrucciones para aplicar en la interfaz, no cambios automáticos.

## Límite actual

El primer grafo conecta productos y fuentes. Para navegar concepto por concepto harán falta notas conceptuales revisadas y enlaces que expliquen relaciones (por ejemplo, prerrequisito o aplicación). Un enlace no certifica dominio ni respaldo de una afirmación. La vista canvas es un mapa estático del flujo; el grafo de Obsidian se construye a partir de enlaces reales entre notas.

Documentación: [Graph view, Obsidian Help](https://obsidian.md/help/plugins/graph).
