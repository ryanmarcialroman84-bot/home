---
name: new-project
description: Create a new project in repos/ by running scripts/new_project.py, asking for its parameters first, then offer to start working on it.
argument-hint: [project-name]
disable-model-invocation: true
---

Create a new project with `scripts/new_project.py`. Requested name: $ARGUMENTS

The script does all the work. Don't create or edit project files yourself.

## 1. Ask the parameters

Use one AskUserQuestion call:
- **Name:** only if no name was given above. Offer 2-3 suggestions if the user said what
  it's for, otherwise ask them to type it via "Other". Recommend names without hyphens
  (Python can't import `src/my-thing`).
- **Push:** "No, local only (Recommended)" / "GitHub (private)" / "GitLab (private)".

If `repos/<name>` already exists, say so and stop: suggest `/work-on <name>` or another
name.

## 2. Run the script

From the home workspace root:

```
python scripts/new_project.py <name> --push <none|github|gitlab>
```

Always pass `--push` so the script doesn't wait for input. If it fails, show the error
and stop; don't fix things by hand without asking.

Report what was created (and the remote URL, if pushed) in two or three lines.

## 3. Work on it?

Ask with AskUserQuestion: "Work on <name> now?" with "Yes (Recommended)" / "No".
- **Yes:** call the Skill tool with "work-on" and argument `<name>`.
- **No:** mention `/work-on <name>` for later.
