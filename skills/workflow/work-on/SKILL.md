---
name: work-on
description: Switch focus to one or more codebases in repos/ (or next to the home folder) and load their context. Use when the user types /work-on <name> [<name> ...] or says they want to work on a specific project, or on a task spanning several repos.
argument-hint: <repo-name> [<repo-name> ...]
---

The user wants to work on: $ARGUMENTS

Treat each space-separated word as a repo name. One name = single-repo mode.
Two or more = multi-repo mode.

## 1. Find each repo

For each name, look for a folder matching it (case-insensitive) in this order:
1. `repos/<name>` inside this workspace
2. `../<name>`, a sibling of the home folder

- If no name was given, list the folders in both places and ask which one(s).
- If any name has no match, list what's available and ask. Don't guess.
- If a name matches more than one folder, ask which one.
- Resolve all names before loading anything.

## 2. Load context for each repo

From each repo root, read whichever of these exist:
- `CLAUDE.md` and `AGENTS.md`: follow these as instructions for all work in that repo.
- `README.md`
- The project manifest (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `*.csproj`, etc.)

Also run `git -C <path> status --short --branch` and `git -C <path> log --oneline -5`
if it's a git repo.

In multi-repo mode, also look for how the repos connect: shared package names,
dependencies of one on another, API clients and endpoints, shared config or schemas.
Keep this quick: manifests and READMEs first, a few targeted searches at most.

## 3. Report briefly

For each repo, at most ~6 lines:
- **Repo:** path, branch, clean or dirty
- **What it is:** one sentence
- **Stack:** language/framework and how to build or test it, if known
- **Recent work:** last couple of commits
- Any instructions from its CLAUDE.md/AGENTS.md worth flagging

In multi-repo mode, add a **How they connect** section (2-4 lines), or say that no
link was found.

If a folder is empty or isn't a git repo, say so plainly.

Then ask what to work on. Don't start changing anything yet.

## For the rest of the session

Treat these repos as the targets. Run commands from the relevant repo's root
(`cd <path> && <command>` or `git -C <path>`). Make code changes there, not in the
home workspace, unless the user says otherwise.

Always point Grep/Glob at a repo path: `repos/` is gitignored, so searches from the
home root silently skip it. To search across several repos, search each path.
If a repo has its own `.claude/` folder, mention it: its settings and skills don't
apply when working from home.

In multi-repo mode:
- Before changing something another repo depends on (an API, a shared type, a config
  key), find its users in the other repos and say which will need updating.
- Keep each repo's changes and commits separate. Never commit across repos in one step.
- When summarizing work, group it by repo.
