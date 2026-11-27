# Introduction and Git Architecture

## What is version control?

A **version control system** (VCS) is a tool that records the changes made to a set of files over time, so that you can recover any earlier version, know who changed what and when, and work as a team without overwriting each other's work.

Without such a system, it is common to end up with folders like these:

```text
final_project.zip
final_project_v2.zip
final_project_v2_GOOD.zip
final_project_v2_GOOD_for_real.zip
```

Git replaces all of this with **a single project with a complete history** of changes.

### Types of version control systems

| Type | How it works | Examples |
| :--- | :--- | :--- |
| **Local** | The history is stored only on the user's computer. | RCS |
| **Centralized** (CVCS) | A single server stores the history; users depend on it to work. | Subversion (SVN), CVS |
| **Distributed** (DVCS) | Every user has a **full copy** of the repository with its entire history. | **Git**, Mercurial |

## What is Git?

**Git** is a distributed version control system (DVCS) created by **Linus Torvalds in 2005** to manage the development of the Linux kernel. It records every change made to a project's files over time, making it easy for several developers to work at the same time without overwriting each other's code.

Its main features are:

* :material-lightning-bolt: **Fast:** almost every operation is local, with no dependency on the network.
* :material-source-branch: **Lightweight branches:** creating and merging branches is instantaneous.
* :material-shield-check: **Integrity:** every version is identified by a SHA-1 *hash*, so the history cannot be modified without Git noticing.
* :material-lan-disconnect: **Offline work:** you can make *commits* and browse the history without an Internet connection.
* :material-license: **Free and open source:** distributed under the GNU GPL v2 license.

## Key concepts

| Concept | Meaning |
| :--- | :--- |
| **Repository** | Project folder tracked by Git. It contains the hidden `.git` subfolder with the full history. |
| **Commit** | Snapshot of the project at a given moment, with author, date and message. |
| **Branch** | Independent line of development. The main branch is usually called `main`. |
| **HEAD** | Pointer that shows which branch and commit you are working on right now. |
| **Remote** | Copy of the repository hosted on a server (for example, GitHub). By default it is called `origin`. |
| **Clone** | Download a full copy of a remote repository. |
| **Merge** | Combine the changes from one branch into another. |

## Git's three main states

To master Git it is essential to understand the three areas that files go through on your local machine:

1. **Working Directory:** the visible folder where you edit, create or delete your files.
2. **Staging Area / Index:** an intermediate area where you choose which specific changes will be part of the next snapshot.
3. **Local repository (`.git`):** the hidden database where Git permanently stores the complete history of *commits*.

## Workflow overview

The following diagram shows how changes travel from the local directory to the remote repository in the cloud:

![Git architecture and workflow](img/arquitectura.svg)

The usual cycle is:

1. You modify files in the **working directory**.
2. You select the changes you want to save with `git add` (they move to the **staging area**).
3. You save them permanently with `git commit` (they move to the **local repository**).
4. You share them with your team with `git push` (they move to the **remote repository**).
5. You download your teammates' changes with `git pull`.

## File lifecycle

Every file in your project can be in one of these states:

![Lifecycle of a file in Git](img/ciclo-vida.svg)

* **Untracked:** a new file that Git does not track yet.
* **Unmodified:** a tracked file that has not changed since the last commit.
* **Modified:** a tracked file with changes that have not been staged.
* **Staged:** a change marked to be included in the next commit.

??? note "Key difference between Git and GitHub"
    * **Git** is the local tool installed on your computer that manages the version history in the hidden `.git` folder.
    * **GitHub** is the cloud platform that hosts a remote copy of that repository so you can share it with teammates, review changes and publish it on the Internet.

    There are alternatives to GitHub such as **GitLab**, **Bitbucket** or **Gitea**; all of them use Git under the hood.

For the official in-depth technical reference, see the [official Pro Git book](https://git-scm.com/book/en/v2).

[Next: Installation :material-arrow-right:](instalacion.md){ .md-button }
