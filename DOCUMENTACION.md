# Documentación técnica del proyecto

- **Proyecto:** Guía Técnica de Git y Control de Versiones
- **Autores:** Daniel Pérez y Pedro Smith
- **Repositorio:** <https://github.com/ZathioPlay/herramienta_git>

Este documento explica cómo está construido el proyecto, qué herramientas se han usado y por qué se eligió cada una. La guía de Git en sí (lo que lee el usuario final) está en la carpeta `docs/`; este archivo describe el proyecto "por dentro".

---

## 1. Qué es el proyecto

Es un sitio web de documentación que enseña a instalar y usar **Git**. Se escribe en archivos Markdown (`.md`) y la herramienta **MkDocs** los convierte en una web estática con buscador, modo oscuro y versión en **español e inglés**.

---

## 2. Estructura de carpetas

```text
herramienta_git/
├── DOCUMENTACION.md        ← este documento
├── DOCUMENTACION.txt       ← la misma documentación en texto plano
├── mkdocs.yml              ← configuración de todo el sitio
├── .gitignore              ← archivos que Git no debe guardar
├── hooks/
│   └── documentacion.py    ← mete este documento en la web (Generado por IA)
├── scripts/
│   └── generar_capturas.py ← genera las capturas de código de este documento (Generado por IA)
└── docs/                   ← contenido del sitio
    ├── es/                 ← páginas en español (idioma por defecto)
    │   ├── index.md
    │   ├── introduccion.md
    │   ├── instalacion.md
    │   ├── uso.md
    │   ├── conclusiones.md
    │   └── documentacion.md ← marca donde se inserta DOCUMENTACION.md
    ├── en/                 ← las mismas páginas traducidas al inglés
    │   ├── index.md … conclusiones.md
    │   └── img/            ← imágenes con el texto en inglés
    └── img/                ← imágenes con el texto en español
        └── codigo/         ← capturas de código de este documento
```

**Por qué esta estructura:**

- **Una carpeta por idioma (`es/`, `en/`).** Cada página tiene el mismo nombre en los dos idiomas, así es fácil saber qué archivo es la traducción de cuál y el plugin de idiomas los empareja solo.
- **Imágenes separadas por idioma.** Los diagramas llevan texto dentro, así que hay una versión en español (`docs/img/`) y otra en inglés (`docs/en/img/`).
- **Las capturas de terminal no se traducen.** `terminal-config.svg` y `terminal-status.svg` solo existen en `docs/img/` porque muestran comandos y salidas de Git, que son iguales en cualquier idioma. Cuando la versión inglesa las pide y no las encuentra en `en/img/`, el plugin usa automáticamente la versión española (opción `fallback_to_default`).
- **`site/` en el `.gitignore`.** `site/` es la carpeta que genera MkDocs al compilar. Es un resultado que se puede volver a crear en cualquier momento, así que no tiene sentido guardarla en el repositorio (solo haría el repositorio más pesado y provocaría conflictos). Por lo mismo se ignora `__pycache__/`, la caché que crea Python al ejecutar el hook.

---

## 3. Herramientas utilizadas y por qué

### 3.1 Git

Sistema de control de versiones. Es a la vez **el tema de la guía** y **la herramienta con la que se ha hecho**. Lo usamos para:

- Guardar cada cambio con un mensaje que explica qué se hizo (`git commit`).
- Poder volver a una versión anterior si algo se rompe.
- Trabajar los dos autores a la vez sin pisarnos el trabajo.

Los mensajes de commit siguen el estilo *Conventional Commits* (`feat:`, `docs:`), que permite ver de un vistazo si un cambio añade algo nuevo o solo toca la documentación.

### 3.2 GitHub

Plataforma donde está alojado el repositorio remoto. Se eligió porque:

- Es el servicio más usado y el que se explica en la propia guía.
- Permite que los dos autores se sincronicen con `git push` y `git pull`.
- Ofrece **GitHub Pages**, que publica el sitio web gratis.

### 3.3 MkDocs

Generador de sitios estáticos pensado para documentación. Se eligió frente a otras opciones (escribir HTML a mano, WordPress, Google Docs…) porque:

- **Se escribe en Markdown**, un formato de texto simple que se aprende en minutos.
- **El resultado es HTML estático:** no necesita base de datos ni servidor especial, se puede alojar en GitHub Pages.
- **Todo es texto plano**, así que Git puede comparar versiones línea a línea. Con un `.docx` o un PDF esto no es posible.
- Con `mkdocs serve` se ve el resultado en el navegador mientras se escribe.

### 3.4 Material for MkDocs (tema)

Es el tema visual del sitio (`theme: name: material`). Se eligió porque es el tema más completo y usado de MkDocs y trae de serie lo que necesitábamos:

| Opción en `mkdocs.yml` | Para qué sirve |
| :--- | :--- |
| `language: es` | Los textos de la interfaz (buscador, botones) salen en español. |
| `palette` con `default` y `slate` | Modo claro y modo oscuro con un botón para cambiar. Colores índigo y azul para un aspecto sobrio y técnico. |
| `search.suggest` | El buscador sugiere palabras mientras se escribe. |
| `search.highlight` | Resalta en la página la palabra buscada. |
| `content.code.copy` | Botón para copiar cada bloque de código. Imprescindible en una guía de comandos: el lector copia el comando sin errores al teclearlo. |
| `content.tabs.link` | Si el lector elige una pestaña (por ejemplo "Windows"), todas las pestañas iguales de la página cambian a la vez. |
| `navigation.footer` | Botones de "anterior / siguiente" al final de cada página para leer la guía en orden. |
| `navigation.top` | Botón para volver arriba en las páginas largas (como `uso.md`). |

Así queda esta parte en `mkdocs.yml`:

![Configuración del tema en mkdocs.yml](docs/img/codigo/mkdocs-tema.svg)

### 3.5 Plugin `mkdocs-static-i18n` (idiomas)

Es el plugin que permite tener el sitio en **español e inglés**. Se configuró así:

| Opción | Por qué |
| :--- | :--- |
| `docs_structure: folder` | Cada idioma va en su carpeta (`es/`, `en/`). Es más ordenado que mezclar `index.md` e `index.en.md` en la misma carpeta, como se hacía en una versión anterior del proyecto. |
| `fallback_to_default: true` | Si falta un archivo en inglés, se usa el español en lugar de dar error. Es lo que permite no duplicar las capturas de terminal. |
| `reconfigure_material: true` | Añade al tema el selector de idioma y traduce sus textos. |
| `reconfigure_search: true` | El buscador entiende los dos idiomas. |
| `nav_translations` | Traduce los títulos del menú lateral ("Inicio" → "Home", etc.). |
| `site_name`, `site_description` y `palette` dentro de `en` | El título, la descripción y los textos del botón de modo oscuro salen en inglés en la versión inglesa. |

![Configuración del plugin de idiomas en mkdocs.yml](docs/img/codigo/mkdocs-idiomas.svg)

La versión en español se publica en la raíz del sitio y la inglesa en `/en/`.

El plugin `search` se declara de forma explícita porque, en cuanto se añade cualquier plugin en `mkdocs.yml`, MkDocs deja de activar el buscador por defecto.

### 3.6 Extensiones de Markdown

Markdown básico se queda corto para una guía técnica. Estas extensiones añaden elementos que se usan en las páginas:

| Extensión | Para qué la usamos | Ejemplo en el proyecto |
| :--- | :--- | :--- |
| `admonition` | Cajas de aviso de colores (`!!! tip`, `!!! warning`, `!!! danger`…). Destacan consejos y peligros, por ejemplo antes de un comando que borra cambios. | 7 avisos repartidos por las páginas |
| `pymdownx.details` | Avisos plegables (`???`) para información extra que no todo el mundo necesita. | 3 bloques plegables |
| `pymdownx.superfences` | Permite meter bloques de código dentro de avisos y pestañas. | Comandos dentro de las pestañas de instalación |
| `pymdownx.tabbed` | Pestañas. Se usan para separar las instrucciones por sistema operativo (Windows / Linux / macOS) sin alargar la página. | 7 pestañas entre `instalacion.md` y `uso.md` |
| `pymdownx.highlight` | Colorea el código según el lenguaje (`bash`, `powershell`, `gitignore`…). | 25 bloques de código |
| `pymdownx.inlinehilite` | Colorea también el código dentro de una frase. | |
| `pymdownx.keys` | Dibuja teclas, por ejemplo `++enter++` se ve como una tecla real. | Instrucciones del instalador |
| `pymdownx.emoji` | Iconos de Material (`:material-download:`) en la tabla de la portada. | Tabla de contenidos de `index.md` |
| `tables` | Tablas. | Tabla de contenidos y chuleta de comandos |
| `attr_list` | Añade clases a elementos; con ella el enlace "Comenzar con la Introducción" se ve como un botón. | `{ .md-button .md-button--primary }` |
| `md_in_html` | Permite escribir Markdown dentro de etiquetas HTML. | |

![Extensiones de Markdown en mkdocs.yml](docs/img/codigo/mkdocs-extensiones.svg)

Por ejemplo, así se escriben las pestañas de Linux y macOS en la página de instalación. Cada `===` abre una pestaña y todo lo que va con sangría debajo es su contenido:

![Pestañas por sistema operativo en instalacion.md](docs/img/codigo/pagina-pestanas.svg)

### 3.7 Hook: este documento dentro de la web

MkDocs solo publica lo que hay dentro de `docs/`, y este archivo está en la raíz del proyecto. Para que también se vea en la web (en el menú, como **Documentación técnica**) sin tener que copiarlo, se usa un **hook**: un pequeño script de Python que MkDocs ejecuta mientras genera la web.

- `docs/es/documentacion.md` solo contiene una marca: `<!-- DOCUMENTACION.md -->`.
- Al generar esa página, el hook cambia la marca por el contenido de este archivo.
- De paso corrige las rutas de las imágenes: aquí apuntan a `docs/img/...` para que se vean en GitHub y en VS Code, pero dentro de la web tienen que apuntar a `img/...`.

Así solo hay **una copia** de la documentación y la web nunca se queda desactualizada.

![Código del hook que inserta la documentación en la web](docs/img/codigo/hook-documentacion.svg)

En `mkdocs.yml` se activa con `hooks: [hooks/documentacion.py]`. Además, la opción `watch: [DOCUMENTACION.md]` hace que `mkdocs serve` recargue la web también cuando se edita este archivo, aunque esté fuera de `docs/`.

---

## 4. Las imágenes: generadas con IA en formato SVG

### 4.1 Cómo se crearon

Las 8 imágenes de la guía (y sus 6 versiones en inglés) **se han generado con inteligencia artificial**. No son fotos ni dibujos hechos con un programa de diseño: le pedimos a una IA que escribiera directamente el **código** de cada diagrama, describiéndole qué tenía que aparecer (por ejemplo: "un diagrama con la rama `main` y una rama `feature/login` que se separa y luego se fusiona"). Después revisamos que lo que muestra cada imagen sea correcto según el contenido de la guía.

| Imagen | Qué muestra | Dónde se usa |
| :--- | :--- | :--- |
| `arquitectura.svg` | Las zonas de Git (directorio de trabajo, staging, repositorio local y remoto) y los comandos que mueven archivos entre ellas | Portada e Introducción |
| `ciclo-vida.svg` | Los estados de un archivo (sin seguimiento, modificado, preparado, confirmado) | Introducción |
| `instalacion-windows.svg` | Los pasos del asistente de instalación de Git para Windows | Instalación |
| `terminal-config.svg` | Una terminal con los comandos de configuración inicial (`git config`) | Instalación |
| `terminal-status.svg` | La salida del comando `git status` | Uso |
| `terminal-log.svg` | El historial en forma de grafo con `git log` | Uso |
| `ramas.svg` | Crear una rama, trabajar en paralelo y fusionarla | Uso |
| `flujo-colaborativo.svg` | Dos compañeros trabajando con el mismo repositorio de GitHub | Uso |

### 4.2 Qué es un SVG y cómo funciona

**SVG** (*Scalable Vector Graphics*) es un formato de imagen **vectorial**. A diferencia de un PNG o un JPG, que guardan una cuadrícula de píxeles de colores, un SVG es un **archivo de texto** con instrucciones de dibujo: "pon un círculo aquí", "traza una línea de este punto a este otro", "escribe este texto".

El navegador lee esas instrucciones y dibuja la imagen al mostrar la página. Este es un trozo real de `docs/img/ramas.svg`, simplificado:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 320">
  <!-- Fondo blanco con esquinas redondeadas -->
  <rect width="900" height="320" rx="12" fill="#ffffff"/>

  <!-- Título -->
  <text x="450" y="30" text-anchor="middle" font-size="20">Ramas: crear, trabajar en paralelo y fusionar</text>

  <!-- Línea recta de la rama main -->
  <line x1="80" y1="220" x2="760" y2="220" stroke="#4f46e5"/>

  <!-- Curva de la rama feature/login: sale de main, sube y vuelve a bajar -->
  <path d="M200,220 C250,220 270,110 320,110 L480,110 C560,110 620,220 680,220" stroke="#16a34a"/>

  <!-- Cada commit es un círculo -->
  <circle cx="80" cy="220" r="18" fill="#4f46e5"/>
  <text x="80" y="225">C1</text>
</svg>
```

Este es el comienzo del archivo real:

![Código SVG real de ramas.svg](docs/img/codigo/svg-ramas.svg)

Y esta es la imagen que dibuja el navegador a partir de ese código:

![Diagrama de ramas resultante](docs/img/ramas.svg)

Qué significa cada elemento:

- **`viewBox="0 0 900 320"`**: crea un lienzo de 900 × 320 unidades. Todas las posiciones se miden desde la esquina de arriba a la izquierda (`x` hacia la derecha, `y` hacia abajo).
- **`<rect>`**: un rectángulo. `rx` redondea las esquinas.
- **`<line>`**: una línea recta entre dos puntos (`x1,y1` → `x2,y2`).
- **`<path>`**: un trazo libre. `M` mueve el lápiz a un punto, `C` dibuja una curva y `L` una recta. Así se dibuja la rama que se separa de `main`.
- **`<circle>`**: un círculo con centro en `cx,cy` y radio `r`. Cada commit (C1, C2, F1…) es uno.
- **`<text>`**: texto. Por eso el texto de los diagramas es real y se puede seleccionar o traducir.
- **`fill` y `stroke`**: color de relleno y color del borde, en hexadecimal. Usamos los mismos colores que el tema de la web (índigo `#4f46e5` para `main`, verde `#16a34a` para la rama).

### 4.3 Por qué SVG y no PNG o capturas de pantalla

- **Se ve nítido a cualquier tamaño.** Al ser instrucciones y no píxeles, no se pixela en pantallas grandes, en móviles ni al hacer zoom.
- **Pesa muy poco.** Cada imagen ocupa unos pocos kilobytes (entre 17 y 53 líneas de texto).
- **Se puede editar con un editor de texto.** Para cambiar una palabra o un color basta con abrir el `.svg` en VS Code. Así se hicieron las versiones en inglés: copiar el archivo y traducir los `<text>`.
- **Git puede seguir sus cambios.** Al ser texto, `git diff` muestra exactamente qué línea se modificó, igual que con el Markdown. Con un PNG Git solo sabe que "el archivo binario ha cambiado".
- **La IA lo genera bien.** Como es código, una IA puede escribirlo directamente a partir de una descripción, y el resultado se puede revisar y corregir a mano.
- **Las capturas de terminal son más limpias.** En lugar de una captura real (con datos personales, rutas del ordenador o la resolución de la pantalla), el SVG reproduce solo la salida que interesa explicar.

### 4.4 Cómo se insertan en las páginas

Con la sintaxis normal de imágenes de Markdown:

```markdown
![Diagrama de creación y fusión de ramas](img/ramas.svg)
```

El texto entre corchetes es el **texto alternativo**: lo leen los lectores de pantalla para personas con discapacidad visual y se muestra si la imagen no carga. En cada idioma está escrito en su idioma.

### 4.5 Las capturas de código de este documento

Las capturas de código de este documento (las ventanas oscuras con código de colores) **no** están hechas con IA ni con capturas de pantalla. Las genera el script `scripts/generar_capturas.py`:

1. Lee las líneas reales de cada archivo (`mkdocs.yml`, `instalacion.md`, `ramas.svg`…). En `mkdocs.yml` busca cada bloque por su nombre (`theme`, `plugins`…), así que sigue funcionando aunque cambien los números de línea.
2. Colorea el código con **Pygments**, la misma librería que usa MkDocs para colorear los bloques de código, con los colores del tema oscuro de VS Code.
3. Dibuja cada captura como un SVG con aspecto de ventana de editor, con los números de línea a la izquierda.

Así las capturas siempre coinciden con el código de verdad. Si el código cambia, basta con volver a generarlas:

```bash
python scripts/generar_capturas.py
```

La captura de la terminal (sección 5) reproduce la salida real de `mkdocs serve`, quitando las líneas menos importantes y acortando la ruta de la carpeta.

---

## 5. Cómo trabajar con el proyecto

### Instalar lo necesario (una sola vez)

```bash
pip install mkdocs-material mkdocs-static-i18n
```

### Ver la web en local mientras se escribe

```bash
mkdocs serve
```

![Salida de mkdocs serve en la terminal](docs/img/codigo/terminal-mkdocs-serve.svg)

Se abre en <http://127.0.0.1:8000> y se recarga sola al guardar un archivo. La versión inglesa está en <http://127.0.0.1:8000/en/>.

### Generar la web

```bash
mkdocs build
```

Crea la carpeta `site/` con el HTML final.

### Publicar en GitHub Pages

```bash
mkdocs gh-deploy
```

Compila el sitio y lo sube a la rama `gh-pages` del repositorio, que es la que publica GitHub Pages.

### Añadir o cambiar una página

1. Editar el archivo en `docs/es/` **y su traducción** en `docs/en/` (mismo nombre).
2. Si es una página nueva, añadirla en `nav` dentro de `mkdocs.yml` y su traducción en `nav_translations`.
3. Comprobarlo con `mkdocs serve`.
4. Guardar con Git: `git add`, `git commit -m "docs: ..."` y `git push`.

---

## 6. Incidencia resuelta: la carpeta duplicada

Durante el desarrollo apareció una carpeta `herramienta_git/` **dentro** del propio repositorio, con una segunda copia completa del proyecto (otro `docs/`, otro `mkdocs.yml`…). Se coló en el commit `f162135`, probablemente al copiar el proyecto dentro de sí mismo antes de hacer `git add`, y los cambios posteriores se hicieron solo sobre esa copia.

El problema era que `mkdocs.yml` de la raíz seguía apuntando a la versión antigua (solo en español y sin imágenes), así que la web se generaba desactualizada.

**Solución:** se movió la copia interior (la buena, con español, inglés e imágenes) a la raíz con `git mv` y se borraron la versión antigua y la carpeta duplicada. Al usar `git mv`, Git registra los archivos como **movidos** y no como borrados y creados de nuevo, por lo que se conserva su historial.

**Lección aprendida:** antes de hacer commit conviene revisar `git status` para ver qué se va a guardar. Una carpeta nueva inesperada es señal de que algo no está donde debe.
