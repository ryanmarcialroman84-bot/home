# skills

Source of truth for my skills: `skills/<bucket>/<name>/SKILL.md`.
`scripts/install-skills.ps1` links them into `.claude/skills/` so Claude Code loads them.

| Bucket | For |
|---|---|
| [workflow](workflow/) | Planning, interviewing, specs and tickets, handoffs, switching repos, writing skills |
| [coding](coding/) | Code quality: tests, debugging, review, design and architecture |
| [admin](admin/) | Repo setup, triage, PR descriptions, research |

Most skills are copied from Matt Pocock's https://github.com/mattpocock/skills (plugin
v1.3.1, MIT license, see `LICENSE-mattpocock`), some renamed. They're my copies now and
may be edited. Not copied: teach, wait-what, retro, wizard, ask-matt.
Renamed: setup-matt-pocock-skills -> setup-skills.
The `agents/openai.yaml` files are for Codex and aren't used by Claude Code.
