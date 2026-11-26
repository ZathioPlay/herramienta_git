# Conclusiones y Buenas Prácticas

El dominio de Git elimina el riesgo de pérdida de información y sustituye prácticas ineficientes (como guardar copias llamadas `proyecto_final_v2.zip`) por un historial trazable, limpio y reversible.

## Ventajas principales comprobadas

* :material-history: **Trazabilidad total:** cada línea modificada queda asociada a un autor, una fecha y un mensaje descriptivo.
* :material-account-group: **Colaboración asíncrona:** varios integrantes pueden avanzar en paralelo sobre el mismo proyecto desde distintos equipos.
* :material-source-branch: **Desarrollo seguro:** las ramas permiten probar ideas nuevas sin poner en riesgo la versión estable.
* :material-backup-restore: **Recuperación ante errores:** cualquier versión anterior puede restaurarse en segundos.
* :material-rocket-launch: **Despliegue continuo:** integración directa con plataformas como **GitHub Pages** para publicar documentación web en segundos.

## Beneficios para la empresa

| Aspecto | Sin control de versiones | Con Git |
| :--- | :--- | :--- |
| **Copias de seguridad** | Manuales y desordenadas | Automáticas en cada commit y en el remoto |
| **Trabajo en equipo** | Envío de archivos por correo o USB | Repositorio compartido y sincronizado |
| **Errores en producción** | Difícil saber qué cambió | Se localiza el commit exacto y se revierte |
| **Auditoría** | Sin registro de cambios | Historial completo con autor y fecha |
| **Coste** | — | Gratuito y de código abierto |

## Buenas prácticas recomendadas

* **Commits atómicos:** realizar confirmaciones pequeñas y frecuentes que agrupen cambios relacionados entre sí.
* **Mensajes descriptivos:** utilizar prefijos claros en lugar de mensajes genéricos como *"cambios"*.
* **Uso de `.gitignore`:** excluir siempre carpetas temporales, entornos virtuales (`venv/`) o credenciales privadas antes de subir código.
* **Una rama por funcionalidad:** no trabajar directamente sobre `main`.
* **Sincronizar a menudo:** hacer `git pull` antes de empezar y antes de cada `git push`.

### Convención de mensajes de commit

| Prefijo | Uso | Ejemplo |
| :--- | :--- | :--- |
| `feat:` | Nueva funcionalidad | `feat: añadir pantalla de login` |
| `fix:` | Corrección de un error | `fix: corregir enlace roto en el menú` |
| `docs:` | Cambios en la documentación | `docs: completar sección de instalación` |
| `style:` | Formato, sin cambiar la lógica | `style: ajustar sangría del YAML` |
| `refactor:` | Reestructurar código sin cambiar su comportamiento | `refactor: separar funciones de validación` |
| `chore:` | Tareas de mantenimiento | `chore: actualizar .gitignore` |

## Chuleta de comandos esenciales

| Comando | Descripción |
| :--- | :--- |
| `git init` | Crea un repositorio nuevo en la carpeta actual. |
| `git clone <url>` | Descarga una copia completa de un repositorio remoto. |
| `git status` | Muestra el estado de los archivos. |
| `git add <archivo>` | Prepara cambios para el próximo commit. |
| `git commit -m "msg"` | Guarda los cambios preparados en el historial. |
| `git diff` | Muestra línea por línea las diferencias antes de confirmar. |
| `git log --oneline` | Resume el historial de forma compacta. |
| `git switch -c <rama>` | Crea una rama y se cambia a ella. |
| `git merge <rama>` | Fusiona una rama en la actual. |
| `git pull` | Descarga y fusiona los cambios del remoto. |
| `git push` | Sube los commits locales al remoto. |
| `git restore <archivo>` | Descarta los cambios no preparados de un archivo. |
| `git revert <hash>` | Anula un commit creando uno nuevo. |
| `git stash` | Guarda temporalmente el trabajo sin confirmar. |

## Conclusión final

Git se ha convertido en una herramienta imprescindible en cualquier entorno técnico, no solo para programadores: también para administradores de sistemas, que versionan scripts y archivos de configuración, y para equipos de documentación, como demuestra este propio manual. Su curva de aprendizaje inicial se compensa rápidamente con la seguridad, el orden y la capacidad de colaboración que aporta al trabajo diario.

[Volver al inicio :material-home:](index.md){ .md-button .md-button--primary }
