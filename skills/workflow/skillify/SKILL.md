---
name: skillify
description: Turn a workflow into a reusable skill, either from what worked in this conversation or from a description.
argument-hint: [optional: what the skill should do, or a name]
disable-model-invocation: true
---

The user wants to turn something into a skill. Extra input: $ARGUMENTS

## 1. Work out the source

- If this conversation contains a workflow that worked (steps taken, corrections the user
  made, a result they were happy with), use that. This is the main use.
- Otherwise use $ARGUMENTS as the description.
- If neither is clear, ask in one short question what the skill should do.

## 2. Check for overlap

List `skills/*/` (each bucket folder). If an existing skill covers the same job, propose updating it
instead of making a new one.

## 3. Distill

From the source, extract:
- **Trigger:** when the skill should be used, and what the user would say or type.
- **Inputs:** what it needs (arguments, files, a repo name).
- **Steps:** the steps that actually worked, in order. Include the user's corrections as
  rules ("don't X", "always Y"). Drop dead ends, one-off details and specific filenames
  unless they're always the same.
- **Output:** what a good result looks like, and when to stop and ask.

## 4. Draft

Write the draft in this shape:

```
---
name: <kebab-case, short, verb-first if possible>
description: <what it does + when to use it, including trigger phrases. One or two sentences.>
argument-hint: <only if it takes arguments>
disable-model-invocation: true   # only if it should run solely when typed
---

<Steps, short and imperative. Use $ARGUMENTS for user input.>
```

Rules:
- Plain ASCII only (no smart quotes, ellipses or emoji).
- Keep the body short. If there's long reference material (templates, checklists), put it in
  a separate file in the skill folder and tell the skill when to read it.
- Use `disable-model-invocation: true` for anything that writes, commits, pushes or
  deletes, or that the user will always trigger themselves.
- Don't hard-code machine-specific paths.

## 5. Confirm, then save

Show the user the proposed name, the description and the full draft. Mention any
judgement calls (model-invoked or not, what was left out). Also propose a bucket
(an existing folder under `skills/`, or a new one). Save to
`skills/<bucket>/<name>/SKILL.md` only after they approve or adjust it, add it to that
bucket's README, then run
`powershell -ExecutionPolicy Bypass -File scripts/install-skills.ps1` to link it.

After saving, tell them that a new chat (or reloading the window) is needed for the
`/` autocomplete to list it. Don't commit unless asked.
