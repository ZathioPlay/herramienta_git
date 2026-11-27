# Introducción y Arquitectura de Git

## ¿Qué es el control de versiones?

Un **sistema de control de versiones** (VCS) es una herramienta que registra los cambios que se hacen sobre un conjunto de archivos a lo largo del tiempo, de forma que se pueda recuperar cualquier versión anterior, saber quién cambió qué y cuándo, y trabajar en equipo sin pisar el trabajo de los demás.

Sin un sistema así, es habitual acabar con carpetas como estas:

```text
proyecto_final.zip
proyecto_final_v2.zip
proyecto_final_v2_BUENO.zip
proyecto_final_v2_BUENO_ahora_si.zip
```

Git sustituye todo esto por **un único proyecto con un historial completo** de cambios.

### Tipos de sistemas de control de versiones

| Tipo | Cómo funciona | Ejemplos |
| :--- | :--- | :--- |
| **Local** | El historial se guarda solo en el ordenador del usuario. | RCS |
| **Centralizado** (CVCS) | Un único servidor guarda el historial; los usuarios dependen de él para trabajar. | Subversion (SVN), CVS |
| **Distribuido** (DVCS) | Cada usuario tiene una **copia completa** del repositorio con todo su historial. | **Git**, Mercurial |

## ¿Qué es Git?

**Git** es un sistema de control de versiones distribuido (DVCS) creado por **Linus Torvalds en 2005** para gestionar el desarrollo del núcleo de Linux. Permite registrar cada cambio realizado sobre los archivos de un proyecto a lo largo del tiempo, facilitando el trabajo simultáneo de varios desarrolladores sin sobrescribir su código.

Sus principales características son:

* :material-lightning-bolt: **Rápido:** casi todas las operaciones son locales, sin depender de la red.
* :material-source-branch: **Ramas ligeras:** crear y fusionar ramas es instantáneo.
* :material-shield-check: **Integridad:** cada versión se identifica con un *hash* SHA-1, por lo que es imposible modificar el historial sin que Git lo detecte.
* :material-lan-disconnect: **Trabajo sin conexión:** puedes hacer *commits* y consultar el historial sin Internet.
* :material-license: **Libre y gratuito:** distribuido bajo licencia GNU GPL v2.

## Conceptos clave

| Concepto | Significado |
| :--- | :--- |
| **Repositorio** | Carpeta del proyecto controlada por Git. Contiene la subcarpeta oculta `.git` con todo el historial. |
| **Commit** | Instantánea (foto) del proyecto en un momento dado, con autor, fecha y mensaje. |
| **Rama** (*branch*) | Línea independiente de desarrollo. La rama principal suele llamarse `main`. |
| **HEAD** | Puntero que indica en qué rama y commit estás trabajando ahora mismo. |
| **Remoto** (*remote*) | Copia del repositorio alojada en un servidor (por ejemplo, GitHub). Por defecto se llama `origin`. |
| **Clonar** | Descargar una copia completa de un repositorio remoto. |
| **Merge** | Fusionar los cambios de una rama en otra. |

## Los tres estados principales de Git

Para dominar Git es fundamental comprender las tres áreas por las que pasan los archivos dentro de tu equipo local:

1. **Directorio de trabajo (*Working Directory*):** Es la carpeta visible donde editas, creas o borras tus archivos.
2. **Área de preparación (*Staging Area / Index*):** Es una zona intermedia donde seleccionas qué cambios concretos formarán parte de la siguiente instantánea.
3. **Repositorio local (`.git`):** Es la base de datos oculta donde Git almacena de forma permanente el historial completo de confirmaciones (*commits*).

## Esquema del flujo de trabajo

En el siguiente diagrama se ilustra el recorrido de los cambios desde el directorio local hasta el repositorio remoto en la nube:

![Arquitectura y flujo de trabajo de Git](img/arquitectura.svg)

El ciclo habitual es:

1. Modificas archivos en el **directorio de trabajo**.
2. Seleccionas los cambios que quieres guardar con `git add` (pasan al **área de preparación**).
3. Los guardas definitivamente con `git commit` (pasan al **repositorio local**).
4. Los compartes con tu equipo con `git push` (pasan al **repositorio remoto**).
5. Descargas los cambios de tus compañeros con `git pull`.

## Ciclo de vida de un archivo

Cada archivo de tu proyecto puede estar en uno de estos estados:

![Ciclo de vida de un archivo en Git](img/ciclo-vida.svg)

* **Sin seguimiento (*untracked*):** archivo nuevo que Git todavía no controla.
* **Sin modificar (*unmodified*):** archivo controlado que no ha cambiado desde el último commit.
* **Modificado (*modified*):** archivo controlado que tiene cambios sin preparar.
* **Preparado (*staged*):** cambio marcado para incluirse en el próximo commit.

??? note "Diferencia clave entre Git y GitHub"
    * **Git** es la herramienta local que se instala en tu ordenador y gestiona el historial de versiones en la carpeta oculta `.git`.
    * **GitHub** es la plataforma en la nube que aloja una copia remota de ese repositorio para compartirlo con compañeros, revisar cambios y publicarlo en Internet.

    Existen alternativas a GitHub como **GitLab**, **Bitbucket** o **Gitea**; todas utilizan Git por debajo.

Para profundizar en la referencia técnica oficial, consulta el [libro oficial Pro Git](https://git-scm.com/book/es/v2).

[Siguiente: Instalación :material-arrow-right:](instalacion.md){ .md-button }
