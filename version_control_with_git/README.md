# My Learning Notes: Version Control with Git

> My personal notes while studying **Udacity -- Version Control with Git
> (UD123)**.\
> I wrote these notes in a practical way so I can come back later,
> remember the main ideas, and practise the commands.

------------------------------------------------------------------------

## 1. What I learned about version control

### Key idea

Version control is a way to track changes made to files over time. It
helps me see what changed, who changed it, and when. If I make a
mistake, I can inspect an earlier version or recover work.

### Important notes

-   A **repository (repo)** stores project files and their history.
-   A **commit** is a saved checkpoint in the repository's history.
-   A **working directory** is where I edit files.
-   The **staging area** is where I choose which changes will go into
    the next commit.
-   Git is a **distributed** version control system: a local clone
    contains the project's history.
-   Git and GitHub are not the same thing: Git is the version control
    tool; GitHub is a hosting and collaboration platform.

### Remember this workflow

``` text
Edit files → Stage changes → Commit changes → Share/sync with remote
```

------------------------------------------------------------------------

## 2. Setting up Git

Before starting, I should check whether Git is installed and configure
my author details.

``` bash
git --version

git config --global user.name "Your Name"
git config --global user.email "you@example.com"

# Check the configuration
git config --list
```

**My note:** The name and email are recorded in commit metadata. I
should use the identity I want associated with my commits.

------------------------------------------------------------------------

## 3. Creating a repository

I can create a new project folder and initialize it as a Git repository.

``` bash
mkdir my-project
cd my-project

git init
git status
```

### What these commands do

  Command              What I use it for
  -------------------- --------------------------------------------------
  `mkdir my-project`   Create a folder
  `cd my-project`      Move into the folder
  `git init`           Start a new Git repository in the current folder
  `git status`         Check the state of files and changes

**Important:** `git init` creates a hidden `.git` directory. That
directory contains Git's repository data and history. I normally should
not edit it manually.

------------------------------------------------------------------------

## 4. The three areas I need to understand

This is one of the most important concepts for me:

1.  **Working directory** -- where I create and edit files.
2.  **Staging area (index)** -- where I select changes for the next
    commit.
3.  **Repository** -- where Git stores committed snapshots and history.

``` bash
git status                 # See what is changed
git add README.md          # Stage one file
git add .                  # Stage changes under the current directory
git status                 # Check what is staged
git commit -m "Add README" # Save staged changes as a commit
```

**My reminder:** Saving a file in my editor does not automatically
commit it. `git add` stages it; `git commit` records the staged changes.

------------------------------------------------------------------------

## 5. Making useful commits

A commit is a checkpoint. Good commits make the project history easier
to understand.

``` bash
git add index.html
git commit -m "Add homepage"

# Later, after editing the file:
git add index.html
git commit -m "Update homepage content"
```

### Commit message tips

-   Keep the message short but meaningful.
-   Say what the commit changes.
-   Avoid messages like `changes`, `update`, or `stuff`.
-   Make commits small enough that their purpose is clear.

Examples:

``` text
Add project README
Fix navigation link
Update contact page
Add input validation
```

------------------------------------------------------------------------

## 6. Inspecting changes and history

I should review changes before committing and use the history when I
need to understand the project.

``` bash
git status
git diff
git diff --staged

git log
git log --oneline
git show
```

  Command               What it shows
  --------------------- -----------------------------------------------------
  `git status`          Current state of working directory and staging area
  `git diff`            Unstaged changes
  `git diff --staged`   Changes staged for the next commit
  `git log`             Commit history
  `git log --oneline`   Compact commit history
  `git show`            Details of a commit (latest commit by default)

**Useful distinction:** `git diff` normally compares working-directory
changes with the staging area. `git diff --staged` shows what is staged
compared with the last commit.

------------------------------------------------------------------------

## 7. Branches: working on a separate line of development

A branch lets me work on a feature or experiment without immediately
changing the main line of development.

``` bash
# List local branches
git branch

# Create and move to a new branch
git switch -c feature-about-page

# Make changes, then commit them
git add .
git commit -m "Add about page"

# Return to the main branch
git switch main
```

Older Git lessons may use `git checkout` for switching or creating
branches:

``` bash
git checkout -b feature-about-page
git checkout main
```

**My note:** `main` is a common default branch name. Some older
repositories use `master`, so I should check the actual branch name with
`git branch`.

------------------------------------------------------------------------

## 8. Merging branches

When the work on a feature branch is ready, I can merge it into the
branch I want to update.

``` bash
# First switch to the branch that should receive the changes
git switch main

# Merge the feature branch into main
git merge feature-about-page

# Inspect the history
git log --oneline --graph --all
```

### Merge conflicts

A merge conflict can happen when Git cannot automatically combine
changes, for example when two branches change overlapping parts of the
same file.

My usual steps:

1.  Run `git status` to see which files have conflicts.
2.  Open each conflicted file.
3.  Decide what the final content should be and remove conflict markers.
4.  Stage the resolved file.
5.  Finish the merge with a commit if Git asks for one.

``` bash
git status
# Edit the conflicted file and resolve the conflict
git add path/to/file
git commit
```

------------------------------------------------------------------------

## 9. Tags: marking important points

A tag gives a name to a particular commit. Tags are often used to mark
releases.

``` bash
# Create a lightweight tag at the current commit
git tag v1.0

# List tags
git tag

# Inspect a tag
git show v1.0
```

**My note:** A branch usually moves as new commits are added. A tag is
normally used as a fixed label for a particular point in history.

------------------------------------------------------------------------

## 10. Undoing changes carefully

I need to identify where the change is before choosing an undo command.
These commands are not interchangeable.

### Discard an unstaged edit to a tracked file

``` bash
git restore README.md
```

This replaces the working copy with the staged version (or the committed
version if there is no staged version). The discarded edit can be
difficult to recover.

### Unstage a file but keep the edits

``` bash
git restore --staged README.md
```

### Create a new commit that reverses an earlier commit

``` bash
git log --oneline
git revert <commit-id>
```

### Important warning about reset

``` bash
git reset --hard
```

This can move the current branch and discard uncommitted changes. I
should not run it casually, especially in a project with work I need to
keep.

**My safety rule:** Before undoing anything, run `git status`. If the
work matters, make a backup or commit it first.

------------------------------------------------------------------------

## 11. Working with remote repositories and GitHub

A remote is another copy of the repository, usually hosted on a service
such as GitHub. It helps me share work and collaborate.

``` bash
# See configured remotes
git remote -v

# Add a GitHub repository as a remote
git remote add origin <repository-url>

# Push the current branch and set its upstream
git push -u origin main

# Download and integrate remote changes
git pull

# Download remote updates without merging them into my current branch
git fetch
```

### Push, fetch, and pull

-   **push** -- sends my local commits to the remote.
-   **fetch** -- downloads remote updates but does not merge them into
    my current branch.
-   **pull** -- fetches remote updates and integrates them into my
    current branch.

**Security reminder:** I must never commit passwords, API keys, access
tokens, or private credentials. If a secret is committed, deleting it in
a later commit does not necessarily remove it from the repository
history; I should revoke/rotate the exposed secret.

------------------------------------------------------------------------

## 12. A complete practice session

I can use this small exercise to practise the workflow from beginning to
end.

``` bash
# Create a project
mkdir git-notes-practice
cd git-notes-practice
git init

# Create a README file
echo "# My Git Practice" > README.md

# Check, stage, and commit
git status
git add README.md
git status
git commit -m "Create practice README"

# Make another change
echo "Learning Git step by step." >> README.md
git diff
git add README.md
git commit -m "Add learning note"

# Create a branch and make a change
git switch -c add-goals
echo "- Practise Git every day" > goals.txt
git add goals.txt
git commit -m "Add learning goal"

# Merge the branch into main
git switch main
git merge add-goals

# Add a tag and inspect history
git tag v1.0
git log --oneline --graph --all
```

If my initial branch is called `master`, I should use `master` instead
of `main` in the relevant commands.

------------------------------------------------------------------------

## 13. Quick command cheat sheet

  Task                              Command
  --------------------------------- -----------------------------
  Check Git version                 `git --version`
  Start repository                  `git init`
  Check status                      `git status`
  Stage a file                      `git add filename`
  Stage current-directory changes   `git add .`
  Commit staged changes             `git commit -m "message"`
  View history                      `git log`
  Compact history                   `git log --oneline`
  View unstaged changes             `git diff`
  View staged changes               `git diff --staged`
  List branches                     `git branch`
  Create and switch branch          `git switch -c branch-name`
  Switch branch                     `git switch branch-name`
  Merge a branch                    `git merge branch-name`
  Create a tag                      `git tag v1.0`
  List remotes                      `git remote -v`
  Push commits                      `git push`
  Fetch remote updates              `git fetch`
  Pull remote updates               `git pull`

------------------------------------------------------------------------

## 14. Questions I want to be able to answer

-   [ ] What is the difference between Git and GitHub?
-   [ ] What are the working directory, staging area, and repository?
-   [ ] What is the difference between `git add` and `git commit`?
-   [ ] What is the difference between `git diff` and
    `git diff --staged`?
-   [ ] Why would I create a branch?
-   [ ] What happens when I merge a branch?
-   [ ] What is a merge conflict, and how do I resolve one?
-   [ ] When should I use `git revert` instead of a destructive reset?
-   [ ] What is the difference between `git fetch`, `git pull`, and
    `git push`?
-   [ ] Why should I never commit secrets?

## 15. My learning reflection

Use this section to add your own observations as you progress through
the course.

**Concept I understood well:**\
*Write my answer here.*

**Command I need to practise more:**\
*Write my answer here.*

**Mistake I made and how I fixed it:**\
*Write my answer here.*

**One thing I learned today:**\
*Write my answer here.*

------------------------------------------------------------------------

## Reference

-   Course: [Udacity -- Version Control with Git
    (UD123)](https://www.udacity.com/enrollment/ud123)
-   Git documentation: <https://git-scm.com/docs>

> These are original study notes and command examples written as a
> learning companion. They are not an official Udacity transcript or a
> reproduction of course materials. I should compare them with the
> lessons and add my own examples as I progress.
