# Uso y Funcionamiento

En esta sección se detallan los comandos esenciales para inicializar un proyecto, guardar versiones, trabajar con ramas y sincronizar el trabajo con un compañero.

## 1. Crear u obtener un repositorio

Hay dos formas de empezar a trabajar con Git:

=== "Crear un repositorio nuevo"

    Convierte una carpeta normal en un repositorio de Git:

    ```bash
    mkdir mi-proyecto
    cd mi-proyecto
    git init
    ```

    Se crea la carpeta oculta `.git`, donde se guardará todo el historial.

=== "Clonar un repositorio existente"

    Descarga una copia completa de un repositorio remoto con todo su historial:

    ```bash
    git clone git@github.com:usuario/mi-proyecto.git
    cd mi-proyecto
    ```
=== ""

    Convierte una carpeta normal en un repositorio de Git:

    ```bash
    mkdir mi-proyecto
    cd mi-proyecto
    git init
    ```

    Se crea la carpeta oculta `.git`, donde se guardará todo el historial.

## 2. Guardar cambios: `status`, `add` y `commit`

### Consultar el estado

`git status` es el comando más usado: indica en qué rama estás y en qué estado se encuentra cada archivo.

```bash
git status
```

![Salida del comando git status](img/terminal-status.svg)

* En **verde**: cambios preparados que entrarán en el próximo commit.
* En **rojo**: archivos modificados o nuevos que todavía no se han preparado.

### Preparar cambios

```bash
git add archivo.txt      # Prepara un archivo concreto
git add docs/            # Prepara una carpeta entera
git add .                # Prepara todos los cambios del directorio actual
```

### Confirmar cambios (commit)

```bash
git commit -m "feat: estructura inicial del proyecto"
```

!!! tip "Atajo"
    `git commit -am "mensaje"` prepara y confirma a la vez los archivos **ya controlados** que se hayan modificado (no incluye archivos nuevos).

### Ver las diferencias antes de confirmar

```bash
git diff             # Cambios en el directorio de trabajo aún no preparados
git diff --staged    # Cambios preparados que entrarán en el commit
```

## 3. Consultar el historial

```bash
git log                          # Historial completo
git log --oneline                # Una línea por commit
git log --oneline --graph --all  # Historial en forma de árbol con todas las ramas
git show a3f9c21                 # Detalle de un commit concreto
```

![Historial en forma de grafo con git log](img/terminal-log.svg)

Cada commit se identifica con un **hash** (por ejemplo `a3f9c21`). Las etiquetas entre paréntesis indican en qué commit se encuentra cada rama y dónde está `HEAD`.

## 4. Trabajar con ramas

Las ramas permiten desarrollar una funcionalidad nueva sin afectar a la rama principal (`main`). Cuando el trabajo está terminado y probado, se fusiona.

![Diagrama de creación y fusión de ramas](img/ramas.svg)

```bash
git branch                       # Lista las ramas (la actual aparece con *)
git switch -c feature/login      # Crea una rama nueva y se cambia a ella
# ... editar archivos, hacer add y commit ...
git switch main                  # Vuelve a la rama principal
git merge feature/login          # Fusiona la rama en main
git branch -d feature/login      # Borra la rama ya fusionada
```

??? note "`git checkout` frente a `git switch`"
    En tutoriales antiguos verás `git checkout -b rama`. Hace lo mismo que `git switch -c rama`, pero desde Git 2.23 se recomienda `switch` para cambiar de rama y `restore` para restaurar archivos, porque son más claros.

### Resolver conflictos

Un **conflicto** ocurre cuando dos ramas modifican las mismas líneas de un archivo. Git detiene la fusión y marca la zona afectada:

```text
<<<<<<< HEAD
Título: Guía de Git
=======
Título: Manual de Git
>>>>>>> feature/login
```

Para resolverlo:

1. Abre el archivo y deja el contenido correcto, **borrando las marcas** `<<<<<<<`, `=======` y `>>>>>>>`.
2. Prepara el archivo resuelto: `git add archivo.md`
3. Termina la fusión: `git commit`

!!! tip
    Visual Studio Code muestra los conflictos con botones **Accept Current Change**, **Accept Incoming Change** y **Accept Both Changes**, que facilitan mucho la resolución.

## 5. Trabajar con repositorios remotos (GitHub)

El repositorio remoto es el punto de encuentro del equipo: cada integrante sube sus cambios (`push`) y descarga los de los demás (`pull`).

![Flujo colaborativo entre dos compañeros y GitHub](img/flujo-colaborativo.svg)

### Vincular un repositorio local con GitHub

1. Crea un repositorio vacío en GitHub (**New repository**), sin README.
2. Vincúlalo y sube la rama principal:

```bash
git remote add origin git@github.com:usuario/mi-proyecto.git
git branch -M main
git push -u origin main
```

La opción `-u` deja la rama vinculada, así que a partir de ahora basta con `git push` y `git pull`.

### Sincronizar el trabajo diario

```bash
git pull         # Descarga y fusiona los cambios del remoto
git push         # Sube tus commits al remoto
git fetch        # Solo descarga los cambios, sin fusionarlos
git remote -v    # Muestra los remotos configurados
```

!!! warning "Rutina recomendada"
    Haz siempre **`git pull` antes de empezar a trabajar y antes de hacer `git push`**. Si intentas subir cambios y tu compañero ya subió los suyos, Git rechazará el `push` con el error *«Updates were rejected»* hasta que hagas `pull`.

## 6. Deshacer cambios

| Situación | Comando |
| :--- | :--- |
| Descartar cambios de un archivo sin preparar | `git restore archivo.txt` |
| Sacar un archivo del área de preparación | `git restore --staged archivo.txt` |
| Cambiar el mensaje del último commit (no subido) | `git commit --amend -m "nuevo mensaje"` |
| Deshacer el último commit manteniendo los cambios | `git reset --soft HEAD~1` |
| Crear un commit que anula otro ya subido | `git revert a3f9c21` |

!!! danger "Cuidado con `git reset --hard`"
    `git reset --hard` borra los cambios no confirmados de forma **irreversible**. En commits que ya se han subido a GitHub utiliza siempre `git revert`, que no reescribe el historial compartido.

## 7. Ignorar archivos con `.gitignore`

El archivo `.gitignore`, situado en la raíz del proyecto, indica qué archivos no deben controlarse nunca (archivos temporales, dependencias, contraseñas, etc.):

```gitignore
# Entornos virtuales y dependencias
venv/
node_modules/

# Sitio generado por MkDocs
site/

# Credenciales y configuración local
.env
*.key

# Archivos del sistema
.DS_Store
Thumbs.db
```

## 8. Otras utilidades

### Guardar cambios temporalmente (`stash`)

Útil cuando necesitas cambiar de rama pero no quieres hacer commit de un trabajo a medias:

```bash
git stash         # Guarda los cambios y deja el directorio limpio
git stash list    # Lista los cambios guardados
git stash pop     # Recupera el último cambio guardado
```

### Etiquetas de versión (`tag`)

```bash
git tag -a v1.0 -m "Primera versión estable"
git push origin v1.0
```

### Publicar esta documentación en GitHub Pages

```bash
mkdocs gh-deploy
```

Este comando genera el sitio y lo sube automáticamente a la rama `gh-pages` del repositorio.

[Siguiente: Conclusiones :material-arrow-right:](conclusiones.md){ .md-button }
