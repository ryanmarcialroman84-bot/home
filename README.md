# home

My personal Claude Code workspace: skills, tools, notes and experiments.

## Setup on a new machine

1. Clone this repo.
2. Link the skills: `powershell -ExecutionPolicy Bypass -File scripts/install-skills.ps1`
3. Open the folder in VS Code and start Claude Code. The skills load automatically.
4. Clone any codebases you want to work on into `repos/`.

See `CLAUDE.md` for how the workspace is organised.

## New project

`python scripts/new_project.py <name>` creates `repos/<name>`
with git, a README, CLAUDE.md and setup-skills' defaults (local tracker, default labels),
then asks whether to push to a private GitHub/GitLab repo. Add `--push github|gitlab|none`
to skip the question.
