# Usage and Operation

This section covers the essential commands to initialize a project, save versions, work with branches and keep your work in sync with a teammate.

## 1. Create or get a repository

There are two ways to start working with Git:

=== "Create a new repository"

    Turn a regular folder into a Git repository:

    ```bash
    mkdir my-project
    cd my-project
    git init
    ```

    This creates the hidden `.git` folder, where the entire history will be stored.

=== "Clone an existing repository"

    Download a full copy of a remote repository with its entire history:

    ```bash
    git clone git@github.com:username/my-project.git
    cd my-project
    ```

## 2. Saving changes: `status`, `add` and `commit`

### Check the status

`git status` is the most used command: it tells you which branch you are on and the state of each file.

```bash
git status
```

![Output of the git status command](img/terminal-status.svg)

* In **green**: staged changes that will go into the next commit.
* In **red**: modified or new files that have not been staged yet.

### Stage changes

```bash
git add file.txt      # Stage a specific file
git add docs/         # Stage an entire folder
git add .             # Stage every change in the current directory
```

### Commit changes

```bash
git commit -m "feat: initial project structure"
```

!!! tip "Shortcut"
    `git commit -am "message"` stages and commits in one step the **already tracked** files that have been modified (new files are not included).

### See the differences before committing

```bash
git diff             # Unstaged changes in the working directory
git diff --staged    # Staged changes that will go into the commit
```

## 3. Browse the history

```bash
git log                          # Full history
git log --oneline                # One line per commit
git log --oneline --graph --all  # Tree-shaped history with every branch
git show a3f9c21                 # Details of a specific commit
```

![Graph-shaped history with git log](img/terminal-log.svg)

Each commit is identified by a **hash** (for example `a3f9c21`). The labels in parentheses show which commit each branch points to and where `HEAD` is.

## 4. Working with branches

Branches let you develop a new feature without affecting the main branch (`main`). When the work is finished and tested, it is merged.

![Diagram of creating and merging branches](img/ramas.svg)

```bash
git branch                       # List branches (the current one is marked with *)
git switch -c feature/login      # Create a new branch and switch to it
# ... edit files, add and commit ...
git switch main                  # Go back to the main branch
git merge feature/login          # Merge the branch into main
git branch -d feature/login      # Delete the merged branch
```

??? note "`git checkout` vs `git switch`"
    In older tutorials you will see `git checkout -b branch`. It does the same as `git switch -c branch`, but since Git 2.23 `switch` is recommended for changing branches and `restore` for restoring files, because they are clearer.

### Resolving conflicts

A **conflict** occurs when two branches modify the same lines of a file. Git stops the merge and marks the affected area:

```text
<<<<<<< HEAD
Title: Git Guide
=======
Title: Git Manual
>>>>>>> feature/login
```

To resolve it:

1. Open the file and keep the correct content, **deleting the markers** `<<<<<<<`, `=======` and `>>>>>>>`.
2. Stage the resolved file: `git add file.md`
3. Finish the merge: `git commit`

!!! tip
    Visual Studio Code shows conflicts with **Accept Current Change**, **Accept Incoming Change** and **Accept Both Changes** buttons, which make resolving them much easier.

## 5. Working with remote repositories (GitHub)

The remote repository is the team's meeting point: each member pushes their changes (`push`) and downloads everyone else's (`pull`).

![Collaborative workflow between two teammates and GitHub](img/flujo-colaborativo.svg)

### Link a local repository to GitHub

1. Create an empty repository on GitHub (**New repository**), without a README.
2. Link it and push the main branch:

```bash
git remote add origin git@github.com:username/my-project.git
git branch -M main
git push -u origin main
```

The `-u` option sets the upstream branch, so from now on `git push` and `git pull` are enough.

### Daily synchronization

```bash
git pull         # Download and merge changes from the remote
git push         # Upload your commits to the remote
git fetch        # Only download changes, without merging them
git remote -v    # Show the configured remotes
```

!!! warning "Recommended routine"
    Always run **`git pull` before you start working and before running `git push`**. If you try to push and your teammate has already pushed their changes, Git will reject the `push` with the error *"Updates were rejected"* until you `pull`.

## 6. Undoing changes

| Situation | Command |
| :--- | :--- |
| Discard unstaged changes in a file | `git restore file.txt` |
| Remove a file from the staging area | `git restore --staged file.txt` |
| Change the message of the last commit (not pushed) | `git commit --amend -m "new message"` |
| Undo the last commit but keep the changes | `git reset --soft HEAD~1` |
| Create a commit that reverses one already pushed | `git revert a3f9c21` |

!!! danger "Be careful with `git reset --hard`"
    `git reset --hard` deletes uncommitted changes **irreversibly**. For commits already pushed to GitHub, always use `git revert`, which does not rewrite the shared history.

## 7. Ignoring files with `.gitignore`

The `.gitignore` file, located at the root of the project, lists the files that should never be tracked (temporary files, dependencies, passwords, etc.):

```gitignore
# Virtual environments and dependencies
venv/
node_modules/

# Site generated by MkDocs
site/

# Credentials and local configuration
.env
*.key

# System files
.DS_Store
Thumbs.db
```

## 8. Other utilities

### Temporarily save changes (`stash`)

Useful when you need to switch branches but don't want to commit unfinished work:

```bash
git stash         # Save the changes and leave the directory clean
git stash list    # List saved changes
git stash pop     # Restore the last saved change
```

### Version tags (`tag`)

```bash
git tag -a v1.0 -m "First stable release"
git push origin v1.0
```

### Publish this documentation on GitHub Pages

```bash
mkdocs gh-deploy
```

This command builds the site and automatically pushes it to the repository's `gh-pages` branch.

[Next: Conclusions :material-arrow-right:](conclusiones.md){ .md-button }
