# Instalación y Configuración Inicial

Git es multiplataforma y puede instalarse en Windows, Linux y macOS. A continuación se detalla el proceso de instalación y la configuración inicial necesaria antes de empezar a trabajar.

## Requisitos del sistema

| Componente | Requisito mínimo | Recomendado | Estado |
| :--- | :---: | :---: | :---: |
| **Sistema operativo** | Windows 10 / Linux / macOS | Windows 11 o Ubuntu 24.04 | :material-check-circle: |
| **Espacio en disco** | 150 MB libres | 500 MB libres | :material-check-circle: |
| **Terminal** | CMD / PowerShell | Windows Terminal / Git Bash | :material-check-circle: |
| **Editor de código** | Bloc de notas | Visual Studio Code | :material-check-circle: |
| **Cuenta remota** | No obligatoria en local | Cuenta en GitHub | :material-check-circle: |

## Instalación

=== ":material-microsoft-windows: Windows (winget)"

    La forma más rápida es utilizar el gestor de paquetes oficial `winget` desde **PowerShell**:

    ```powershell
    winget install --id Git.Git -e --source winget
    ```

    Al terminar, **cierra y vuelve a abrir la terminal** para que se cargue la variable `PATH`.

=== ":material-microsoft-windows: Windows (instalador)"

    1. Descarga el instalador desde [git-scm.com/download/win](https://git-scm.com/download/win).
    2. Ejecuta el archivo `Git-x.xx.x-64-bit.exe` y sigue el asistente con las opciones de la imagen.

    ![Pasos del asistente de instalación de Git en Windows](img/instalacion-windows.svg)

    !!! tip "Opciones recomendadas"
        En la mayoría de pantallas basta con pulsar **Next**. Las únicas opciones que conviene revisar son el **editor por defecto** (Visual Studio Code) y el **nombre de la rama inicial** (`main`).

=== ":material-linux: Linux"

    ```bash
    # Debian / Ubuntu
    sudo apt update
    sudo apt install git -y

    # Fedora / RHEL
    sudo dnf install git -y

    # Arch Linux
    sudo pacman -S git
    ```

=== ":material-apple: macOS"

    ```bash
    # Con Homebrew
    brew install git

    # O instalando las herramientas de desarrollo de Xcode
    xcode-select --install
    ```

## Verificar la instalación

Abre una terminal (Git Bash, PowerShell o la terminal de tu sistema) y ejecuta:

```bash
git --version
```

Si la instalación es correcta, se mostrará la versión instalada, por ejemplo `git version 2.47.1.windows.1`.

!!! failure "Error: «git» no se reconoce como un comando"
    Significa que Git no está en la variable `PATH`. Cierra y vuelve a abrir la terminal; si el error persiste, reinstala Git marcando la opción **«Git from the command line and also from 3rd-party software»**.

## Configuración inicial

Antes del primer commit es **obligatorio** indicar tu nombre y correo, ya que quedarán registrados en cada cambio que hagas. Esta configuración solo se hace una vez por equipo gracias a la opción `--global`.

```bash
# Identidad del autor (obligatorio)
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"

# Nombre de la rama principal en los repositorios nuevos
git config --global init.defaultBranch main

# Editor por defecto (Visual Studio Code)
git config --global core.editor "code --wait"

# Saltos de línea: Windows -> true | Linux/macOS -> input
git config --global core.autocrlf true

# Comprobar la configuración
git config --global --list
```

El resultado en la terminal debe ser similar a este:

![Configuración inicial de Git en la terminal](img/terminal-config.svg)

??? info "Niveles de configuración"
    | Opción | Ámbito | Archivo donde se guarda |
    | :--- | :--- | :--- |
    | `--system` | Todos los usuarios del equipo | `C:\Program Files\Git\etc\gitconfig` |
    | `--global` | Tu usuario | `~/.gitconfig` |
    | `--local` | Solo el repositorio actual | `.git/config` |

    Un nivel más específico sobrescribe al más general (`local` > `global` > `system`).

## Conectar Git con GitHub mediante SSH

Para subir cambios a GitHub sin escribir la contraseña cada vez, se recomienda usar una **clave SSH**:

1. Genera la clave (pulsa ++enter++ para aceptar las opciones por defecto):

    ```bash
    ssh-keygen -t ed25519 -C "tu-correo@ejemplo.com"
    ```

2. Muestra la clave pública y cópiala:

    ```bash
    cat ~/.ssh/id_ed25519.pub
    ```

3. En GitHub, ve a **Settings → SSH and GPG keys → New SSH key**, pega la clave y guarda.

4. Comprueba la conexión:

    ```bash
    ssh -T git@github.com
    # Hi usuario! You've successfully authenticated...
    ```

!!! warning "Nunca compartas tu clave privada"
    El archivo `id_ed25519` (sin `.pub`) es tu clave **privada**. Solo debe subirse a GitHub el archivo `id_ed25519.pub`.

[Siguiente: Uso y Funcionamiento :material-arrow-right:](uso.md){ .md-button }
