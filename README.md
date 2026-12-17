# Wiki de Investigación

Mis investigaciones documentadas con texto, diagramas (draw.io) y código que funciona.
Se publica como web con [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

## Estructura

```
mkdocs.yml        Configuración de la wiki (menú, tema, plugins)
docs/             Las páginas de la wiki (Markdown + diagramas .drawio.svg)
ejemplos/         El código de cada investigación, con tests
.github/workflows Prueba el código y publica la web en GitHub Pages
```

`docs/` y `ejemplos/` tienen la misma forma: `docs/algoritmos/ordenacion/` ↔ `ejemplos/algoritmos/ordenacion/`.

## Trabajar en local

```bash
pip install -r requirements.txt
mkdocs serve        # abre http://127.0.0.1:8000 y recarga al guardar
pytest              # prueba el código de los ejemplos
```

## Nueva investigación

1. Copia la plantilla de `docs/plantillas/investigacion.md` en `docs/<area>/<tema>/index.md`.
2. Pon el código en `ejemplos/<area>/<tema>/` e inclúyelo en la página con
   `--8<-- "ejemplos/<area>/<tema>/archivo.py:seccion"`.
3. Añade la página al menú (`nav`) en `mkdocs.yml`.
4. Para los diagramas, crea un `.drawio.svg` (VS Code con la extensión *Draw.io Integration*,
   o app.diagrams.net) e insértalo como una imagen.

## Publicar

Cada push a `main` ejecuta los tests y publica la web en GitHub Pages.
Para activarlo la primera vez: **Settings → Pages → Source: GitHub Actions**.
