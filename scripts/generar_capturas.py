"""Genera las capturas de código de DOCUMENTACION.md a partir de los archivos reales.

Cada captura es un SVG con aspecto de ventana de editor (o de terminal) y el
código coloreado. El texto se lee directamente de los archivos del proyecto,
así que si el código cambia basta con volver a ejecutar el script:

    python scripts/generar_capturas.py

Necesita Pygments, que ya viene instalado con mkdocs-material.
"""

from pathlib import Path
from xml.sax.saxutils import escape

from pygments import lex
from pygments.lexers import MarkdownLexer, XmlLexer, YamlLexer
from pygments.token import Comment, Generic, Keyword, Literal, Name, Number, String, Token

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "docs" / "img" / "codigo"

FUENTE = "Consolas, 'Cascadia Mono', 'Courier New', monospace"
TAM = 14          # tamaño de letra
ANCHO_CAR = 7.7   # ancho de un carácter de Consolas a 14 px
ALTO_LIN = 21     # alto de cada línea
MAX_CAR = 100     # las líneas más largas se cortan con "…"

# Colores del tema "Dark+" de Visual Studio Code
COLORES = [
    (Comment, "#6A9955"),
    (Name.Tag, "#569CD6"),
    (Keyword, "#569CD6"),
    (Generic.Heading, "#569CD6"),
    (Generic.Subheading, "#569CD6"),
    (Name.Attribute, "#9CDCFE"),
    (Name.Variable, "#9CDCFE"),
    (Number, "#B5CEA8"),
    (String, "#CE9178"),
    (Literal, "#CE9178"),
]
TEXTO = "#D4D4D4"


def color(tipo):
    for base, c in COLORES:
        if tipo in base:
            return c
    return TEXTO


def leer(ruta, desde, hasta):
    lineas = (RAIZ / ruta).read_text(encoding="utf-8-sig").splitlines()
    return lineas[desde - 1:hasta]


def bloque_yaml(ruta, clave, max_lineas=None):
    """Devuelve (desde, hasta) del bloque de nivel superior "clave:" de un YAML."""
    lineas = (RAIZ / ruta).read_text(encoding="utf-8-sig").splitlines()
    desde = next(i for i, l in enumerate(lineas, 1) if l.startswith(clave + ":"))
    hasta = desde
    for i in range(desde, len(lineas)):
        l = lineas[i]
        if l and not l.startswith((" ", "#")):
            break
        if l.strip():
            hasta = i + 1
    if max_lineas:
        hasta = min(hasta, desde + max_lineas - 1)
    return desde, hasta


def buscar(ruta, texto):
    """Número de la primera línea que empieza por texto."""
    lineas = (RAIZ / ruta).read_text(encoding="utf-8-sig").splitlines()
    return next(i for i, l in enumerate(lineas, 1) if l.startswith(texto))


def recortar(linea):
    return linea if len(linea) <= MAX_CAR else linea[:MAX_CAR - 1] + "…"


def colorear(lineas, lexer):
    """Devuelve, por cada línea, una lista de (texto, color)."""
    texto = "\n".join(recortar(l) for l in lineas) + "\n"
    resultado, actual = [], []
    for tipo, valor in lex(texto, lexer):
        partes = valor.split("\n")
        for i, parte in enumerate(partes):
            if i > 0:
                resultado.append(actual)
                actual = []
            if parte:
                actual.append((parte, color(tipo)))
    return resultado


def ventana(ancho, alto, fondo, barra, titulo):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" '
        f'width="{ancho}" font-family="{FUENTE}">',
        f'  <rect width="{ancho}" height="{alto}" rx="10" fill="{fondo}"/>',
        f'  <path d="M0,10 a10,10 0 0 1 10,-10 h{ancho - 20} a10,10 0 0 1 10,10 v26 h-{ancho} z" fill="{barra}"/>',
        '  <circle cx="20" cy="18" r="6" fill="#FF5F57"/>',
        '  <circle cx="40" cy="18" r="6" fill="#FEBC2E"/>',
        '  <circle cx="60" cy="18" r="6" fill="#28C840"/>',
        f'  <text x="{ancho / 2}" y="23" text-anchor="middle" font-size="13" '
        f'font-family="Segoe UI, Helvetica, Arial, sans-serif" fill="#CCCCCC">{escape(titulo)}</text>',
    ]


def linea_svg(x, y, trozos):
    tspans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in trozos)
    return f'  <text x="{x}" y="{y}" font-size="{TAM}" xml:space="preserve" style="white-space:pre">{tspans}</text>'


def captura_codigo(nombre, ruta, desde, hasta, lexer):
    lineas = leer(ruta, desde, hasta)
    coloreadas = colorear(lineas, lexer)
    gutter = len(str(hasta)) * ANCHO_CAR + 24
    largo = max(len(recortar(l)) for l in lineas)
    ancho = int(gutter + 16 + largo * ANCHO_CAR + 24)
    ancho = max(ancho, 420)
    alto = 36 + 14 + len(lineas) * ALTO_LIN + 12

    svg = ventana(ancho, alto, "#1E1E1E", "#2D2D2D", f"{ruta}  (líneas {desde}-{hasta})" if hasta > desde else ruta)
    svg.append(f'  <rect x="0" y="36" width="{gutter}" height="{alto - 46}" fill="#1E1E1E"/>')
    for i, trozos in enumerate(coloreadas):
        y = 36 + 14 + (i + 1) * ALTO_LIN - 6
        svg.append(f'  <text x="{gutter - 8}" y="{y}" font-size="{TAM}" text-anchor="end" fill="#858585">{desde + i}</text>')
        svg.append(linea_svg(gutter + 16, y, trozos))
    svg.append("</svg>")
    guardar(nombre, svg)


def captura_terminal(nombre, titulo, lineas):
    """lineas: lista de listas de (texto, color)."""
    largo = max(sum(len(t) for t, _ in l) for l in lineas)
    ancho = int(24 + largo * ANCHO_CAR + 24)
    alto = 36 + 14 + len(lineas) * ALTO_LIN + 12
    svg = ventana(ancho, alto, "#0C0C0C", "#1F1F1F", titulo)
    for i, trozos in enumerate(lineas):
        y = 36 + 14 + (i + 1) * ALTO_LIN - 6
        svg.append(linea_svg(24, y, trozos))
    svg.append("</svg>")
    guardar(nombre, svg)


def guardar(nombre, svg):
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / nombre).write_text("\n".join(svg) + "\n", encoding="utf-8")
    print("Generada:", (SALIDA / nombre).relative_to(RAIZ))


if __name__ == "__main__":
    yaml, md, xml = YamlLexer(), MarkdownLexer(), XmlLexer()

    from pygments.lexers import PythonLexer

    captura_codigo("mkdocs-tema.svg", "mkdocs.yml", *bloque_yaml("mkdocs.yml", "theme"), yaml)
    captura_codigo("mkdocs-idiomas.svg", "mkdocs.yml", *bloque_yaml("mkdocs.yml", "plugins", 15), yaml)
    captura_codigo("mkdocs-extensiones.svg", "mkdocs.yml", *bloque_yaml("mkdocs.yml", "markdown_extensions"), yaml)
    linux = buscar("docs/es/instalacion.md", '=== ":material-linux:')
    captura_codigo("pagina-pestanas.svg", "docs/es/instalacion.md", linux, linux + 21, md)
    hook = buscar("hooks/documentacion.py", "from pathlib")
    captura_codigo("hook-documentacion.svg", "hooks/documentacion.py", hook, hook + 12, PythonLexer())
    captura_codigo("svg-ramas.svg", "docs/img/ramas.svg", 1, 12, xml)

    # Salida real de "mkdocs serve" (solo las líneas principales)
    P, B, G, V, A = "#CCCCCC", "#FFFFFF", "#3B8EEA", "#23D18B", "#E5E510"
    captura_terminal("terminal-mkdocs-serve.svg", "Windows PowerShell", [
        [("PS C:\\herramienta_git> ", P), ("mkdocs", A), (" serve", B)],
        [("INFO    -  ", G), ("Building documentation...", P)],
        [("INFO    -  ", G), ("Cleaning site directory", P)],
        [("INFO    -  ", G), ("mkdocs_static_i18n: Translated 6 navigation elements to 'en'", P)],
        [("INFO    -  ", G), ("Documentation built in 0.59 seconds", P)],
        [("INFO    -  ", G), ("Watching paths for changes: 'docs', 'mkdocs.yml', 'DOCUMENTACION.md'", P)],
        [("INFO    -  ", G), ("Serving on ", P), ("http://127.0.0.1:8000/", V)],
    ])
