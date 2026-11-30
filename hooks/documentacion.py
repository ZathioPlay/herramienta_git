"""Hook de MkDocs: muestra en la web el DOCUMENTACION.md de la raíz del proyecto.

La página docs/es/documentacion.md solo contiene una marca. Al generar la web,
este hook la sustituye por el contenido de DOCUMENTACION.md y corrige las rutas
de las imágenes: en la raíz apuntan a "docs/img/..." (para que se vean en GitHub
y en VS Code) y dentro de la web tienen que apuntar a "img/...".
"""

from pathlib import Path

MARCA = "<!-- DOCUMENTACION.md -->"
ARCHIVO = Path(__file__).resolve().parent.parent / "DOCUMENTACION.md"


def on_page_markdown(markdown, page, config, files, **kwargs):
    if MARCA not in markdown:
        return markdown
    contenido = ARCHIVO.read_text(encoding="utf-8-sig")
    contenido = contenido.replace("](docs/img/", "](img/")
    return markdown.replace(MARCA, contenido)
