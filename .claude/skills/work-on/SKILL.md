---
name: work-on
description: Switch focus to a codebase in repos/ (or next to the home folder) and load its context. Use when the user types /work-on <name> or says they want to work on a specific project.
argument-hint: <repo-name>
---

The user wants to work on: $ARGUMENTS

## 1. Find the repo

Look for a folder matching the name (case-insensitive) in this order:
1. `repos/<name>` inside this workspace
2. `../<name>`, a sibling of the home folder

- If no name was given, list the folders in both places and ask which one.
- If there's no match, list what's available and ask. Don't guess.
- If more than one folder matches, ask which one.

## 2. Load its context

From the repo root, read whichever of these exist:
- `CLAUDE.md` and `AGENTS.md`: follow these as instructions for all work in this repo.
- `README.md`
- The project manifest (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `*.csproj`, etc.)

Also run `git -C <path> status --short --branch` and `git -C <path> log --oneline -5`
if it's a git repo.

## 3. Report briefly

Reply with no more than ~8 lines:
- **Repo:** path, branch, clean or dirty
- **What it is:** one sentence
- **Stack:** language/framework and how to build or test it, if known
- **Recent work:** last couple of commits
- Any instructions from its CLAUDE.md/AGENTS.md worth flagging

If the folder is empty or isn't a git repo, say so plainly.

Then ask what to work on. Don't start changing anything yet.

## For the rest of the session

Treat that repo as the target. Run commands from its root (`cd <path> && <command>` or `git -C <path>`).
Make code changes there, not in the home workspace, unless the user says otherwise.
Always point Grep/Glob at the repo path: `repos/` is gitignored, so searches from the
home root silently skip it. If the repo has its own `.claude/` folder, mention it: its
settings and skills don't apply when working from home.
