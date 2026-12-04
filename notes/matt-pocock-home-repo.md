# Matt Pocock's home repo pattern

Source: https://github.com/mattpocock/skills, plus a screenshot of his private repo.

## Two repos, not one

- **Private home repo**: the folder he always opens. Skills live in `.claude/skills/`, alongside
  folders for areas of his life and work (briefings, standup, chief-of-staff, fitness, loops, state,
  src, scripts, .worktrees). Other projects get worked on from inside it.
- **Public `mattpocock/skills`**: the subset worth sharing, packaged as a Claude Code plugin.
  Skills are grouped into buckets (engineering, productivity, misc, in-progress, deprecated).
  Only the promoted ones ship. Everything else there (changesets, plugin.json, docs) is publishing overhead.

## Skills

- A skill is a folder with `SKILL.md`: a header (`name`, `description`) plus a body of instructions.
- The description is always in context and is how Claude knows when to use the skill. The body
  loads only when the skill is used.
- Extra files next to SKILL.md (templates, checklists) are read only when the body points to them.
  Example: `setup-matt-pocock-skills` carries issue-tracker templates for GitHub, GitLab and local,
  and copies the right one into each project.
- `disable-model-invocation: true` means the skill runs only when I type `/name`.

## Why "always open home" works

In VS Code, Claude runs in the open folder and loads that folder's `.claude/skills`. Cloning
other repos into `repos/` keeps all my skills available while working on them.
Caveat: a cloned repo's own CLAUDE.md may not load automatically, so read it explicitly.
