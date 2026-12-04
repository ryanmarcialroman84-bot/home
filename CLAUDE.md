# Home workspace

This is my personal base for building Claude Code skills and tools, and for ideating,
experimenting and learning. VS Code is always opened on this folder, so everything
here loads in every session.

It starts on my home machine. Later it gets pushed to GitHub, pulled once onto my work
machine (a one-time handoff), and adapted for work there.

## Where things go

- `.claude/skills/<name>/SKILL.md`: finished skills. Folder name = skill name.
- `.claude/agents/`: subagent definitions.
- `ideas/`: one markdown file per idea for a skill or tool. Rough is fine.
- `experiments/`: throwaway attempts, one subfolder each. Promote what works into a skill.
- `notes/`: things I've learned about Claude Code, skills and patterns. One topic per file.
- `scripts/`: helper scripts that skills call.
- `repos/`: other codebases cloned here to work on. Gitignored; each has its own git.
  When working in one, read its own CLAUDE.md / README first.
- `.scratch/`: temporary output. Gitignored.

## Working style

- When I say "capture this idea", write it to `ideas/`. When I say "note that", write to `notes/`.
- Keep things portable: no secrets, and no machine-specific paths in committed files.
- Prefer small, clear skills over big ones. Put detail in supporting files next to SKILL.md.
- Use plain ASCII in skill files and CLAUDE.md (no smart quotes, ellipses or emoji); other characters can get garbled on Windows.
