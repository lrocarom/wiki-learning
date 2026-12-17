# Plantilla de investigación

Copia este bloque en `docs/<area>/<tema>/index.md` para empezar una investigación nueva.
El código va en `ejemplos/<area>/<tema>/`.

````markdown
---
tags:
  - etiqueta1
  - etiqueta2
---

# Título de la investigación

!!! abstract "Resumen"
    Qué se investigó y qué se concluyó, en 2-3 líneas.

| | |
|---|---|
| **Fecha** | AAAA-MM |
| **Estado** | En curso / Terminada |
| **Código** | `ejemplos/<area>/<tema>/` |

## Pregunta
¿Qué quiero averiguar?

## Contexto
Qué se sabe ya y por qué importa.

## Método
Cómo lo voy a comprobar. Diagramas:

![Descripción](diagrama.drawio.svg){ align=right width=400 }

Código incluido desde los ejemplos:

```python
;--8<-- "ejemplos/<area>/<tema>/archivo.py:seccion"
```

## Resultados
Tablas, gráficos, capturas.

## Conclusiones
Qué he aprendido.

## Referencias
- Enlaces, artículos, libros.

## Próximos pasos
- [ ] Siguiente tarea
````
