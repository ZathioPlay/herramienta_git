# Conclusions and Best Practices

Mastering Git eliminates the risk of losing information and replaces inefficient practices (such as saving copies called `final_project_v2.zip`) with a traceable, clean and reversible history.

## Main proven advantages

* :material-history: **Full traceability:** every modified line is linked to an author, a date and a descriptive message.
* :material-account-group: **Asynchronous collaboration:** several team members can work in parallel on the same project from different computers.
* :material-source-branch: **Safe development:** branches let you try new ideas without putting the stable version at risk.
* :material-backup-restore: **Error recovery:** any earlier version can be restored in seconds.
* :material-rocket-launch: **Continuous deployment:** direct integration with platforms such as **GitHub Pages** to publish web documentation in seconds.

## Business benefits

| Aspect | Without version control | With Git |
| :--- | :--- | :--- |
| **Backups** | Manual and disorganized | Automatic with every commit and on the remote |
| **Teamwork** | Files sent by email or USB | Shared, synchronized repository |
| **Production errors** | Hard to know what changed | The exact commit is located and reverted |
| **Auditing** | No record of changes | Full history with author and date |
| **Cost** | — | Free and open source |

## Recommended best practices

* **Atomic commits:** make small, frequent commits that group related changes together.
* **Descriptive messages:** use clear prefixes instead of generic messages such as *"changes"*.
* **Use `.gitignore`:** always exclude temporary folders, virtual environments (`venv/`) and private credentials before pushing code.
* **One branch per feature:** don't work directly on `main`.
* **Sync often:** run `git pull` before you start and before every `git push`.

### Commit message convention

| Prefix | Use | Example |
| :--- | :--- | :--- |
| `feat:` | New feature | `feat: add login screen` |
| `fix:` | Bug fix | `fix: fix broken link in the menu` |
| `docs:` | Documentation changes | `docs: complete installation section` |
| `style:` | Formatting, no logic change | `style: adjust YAML indentation` |
| `refactor:` | Restructure code without changing its behavior | `refactor: split validation functions` |
| `chore:` | Maintenance tasks | `chore: update .gitignore` |

## Essential command cheat sheet

| Command | Description |
| :--- | :--- |
| `git init` | Create a new repository in the current folder. |
| `git clone <url>` | Download a full copy of a remote repository. |
| `git status` | Show the state of the files. |
| `git add <file>` | Stage changes for the next commit. |
| `git commit -m "msg"` | Save the staged changes to the history. |
| `git diff` | Show line-by-line differences before committing. |
| `git log --oneline` | Show a compact summary of the history. |
| `git switch -c <branch>` | Create a branch and switch to it. |
| `git merge <branch>` | Merge a branch into the current one. |
| `git pull` | Download and merge changes from the remote. |
| `git push` | Upload local commits to the remote. |
| `git restore <file>` | Discard unstaged changes in a file. |
| `git revert <hash>` | Reverse a commit by creating a new one. |
| `git stash` | Temporarily save uncommitted work. |

## Final conclusion

Git has become an essential tool in any technical environment, not only for programmers: also for system administrators, who version scripts and configuration files, and for documentation teams, as this very manual shows. Its initial learning curve quickly pays off in the safety, order and collaboration it brings to everyday work.

[Back to home :material-home:](index.md){ .md-button .md-button--primary }
