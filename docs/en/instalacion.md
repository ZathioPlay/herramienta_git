# Installation and Initial Setup

Git is cross-platform and can be installed on Windows, Linux and macOS. Below is the installation process and the initial configuration required before you start working.

## System requirements

| Component | Minimum requirement | Recommended | Status |
| :--- | :---: | :---: | :---: |
| **Operating system** | Windows 10 / Linux / macOS | Windows 11 or Ubuntu 24.04 | :material-check-circle: |
| **Disk space** | 150 MB free | 500 MB free | :material-check-circle: |
| **Terminal** | CMD / PowerShell | Windows Terminal / Git Bash | :material-check-circle: |
| **Code editor** | Notepad | Visual Studio Code | :material-check-circle: |
| **Remote account** | Not required for local use | GitHub account | :material-check-circle: |

## Installation

=== ":material-microsoft-windows: Windows (winget)"

    The fastest way is to use the official `winget` package manager from **PowerShell**:

    ```powershell
    winget install --id Git.Git -e --source winget
    ```

    When it finishes, **close and reopen the terminal** so that the `PATH` variable is reloaded.

=== ":material-microsoft-windows: Windows (installer)"

    1. Download the installer from [git-scm.com/download/win](https://git-scm.com/download/win).
    2. Run the `Git-x.xx.x-64-bit.exe` file and follow the wizard with the options shown in the image.

    ![Git for Windows installation wizard steps](img/instalacion-windows.svg)

    !!! tip "Recommended options"
        On most screens you can just click **Next**. The only options worth reviewing are the **default editor** (Visual Studio Code) and the **initial branch name** (`main`).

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
    # With Homebrew
    brew install git

    # Or by installing the Xcode developer tools
    xcode-select --install
    ```

## Verify the installation

Open a terminal (Git Bash, PowerShell or your system's terminal) and run:

```bash
git --version
```

If the installation is correct, the installed version is shown, for example `git version 2.47.1.windows.1`.

!!! failure "Error: 'git' is not recognized as a command"
    It means Git is not in the `PATH` variable. Close and reopen the terminal; if the error persists, reinstall Git and select the option **"Git from the command line and also from 3rd-party software"**.

## Initial setup

Before your first commit you **must** set your name and email, since they are recorded in every change you make. Thanks to the `--global` option, this only needs to be done once per computer.

```bash
# Author identity (required)
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

# Name of the main branch in new repositories
git config --global init.defaultBranch main

# Default editor (Visual Studio Code)
git config --global core.editor "code --wait"

# Line endings: Windows -> true | Linux/macOS -> input
git config --global core.autocrlf true

# Check the configuration
git config --global --list
```

The output in the terminal should look similar to this:

![Initial Git setup in the terminal](img/terminal-config.svg)

??? info "Configuration levels"
    | Option | Scope | File where it is stored |
    | :--- | :--- | :--- |
    | `--system` | All users on the computer | `C:\Program Files\Git\etc\gitconfig` |
    | `--global` | Your user | `~/.gitconfig` |
    | `--local` | Only the current repository | `.git/config` |

    A more specific level overrides a more general one (`local` > `global` > `system`).

## Connecting Git to GitHub with SSH

To push changes to GitHub without typing your password every time, using an **SSH key** is recommended:

1. Generate the key (press ++enter++ to accept the default options):

    ```bash
    ssh-keygen -t ed25519 -C "your-email@example.com"
    ```

2. Display the public key and copy it:

    ```bash
    cat ~/.ssh/id_ed25519.pub
    ```

3. On GitHub, go to **Settings → SSH and GPG keys → New SSH key**, paste the key and save.

4. Test the connection:

    ```bash
    ssh -T git@github.com
    # Hi username! You've successfully authenticated...
    ```

!!! warning "Never share your private key"
    The `id_ed25519` file (without `.pub`) is your **private** key. Only the `id_ed25519.pub` file should ever be uploaded to GitHub.

[Next: Usage and Operation :material-arrow-right:](uso.md){ .md-button }
