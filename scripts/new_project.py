"""Create a minimal new project in repos/<name>.

Sets it up for the engineering skills with setup-skills' defaults (local markdown
tracker, default triage labels, single-context domain docs), then optionally pushes it
to a private GitHub or GitLab repo.

Usage (from the home folder):
    python scripts/new_project.py <name> [--push github|gitlab|none]
Without --push it asks.
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "skills" / "admin" / "setup-skills"

CLAUDE_MD = """# {name}

New project, not yet described.

## Agent skills

### Issue tracker

Issues live as local markdown files under `.scratch/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default labels: needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
"""


def run(*cmd, cwd):
    """Run a command in cwd; exit with a message if it fails."""
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        sys.exit(f"Command failed: {' '.join(cmd)}")


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def ask_push() -> str:
    answer = input("Push to a private remote? [g]itHub / git[l]ab / [n]o (default n): ").strip().lower()
    return {"g": "github", "github": "github", "l": "gitlab", "gitlab": "gitlab"}.get(answer, "none")


def main():
    parser = argparse.ArgumentParser(description="Create a minimal new project in repos/<name>.")
    parser.add_argument("name")
    parser.add_argument("--push", choices=["github", "gitlab", "none"])
    args = parser.parse_args()
    name = args.name

    # 1. Name
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name):
        sys.exit(f"Invalid name '{name}'. Use letters, digits, '.', '_' or '-'.")
    p = ROOT / "repos" / name
    if p.exists():
        sys.exit(f"repos/{name} already exists. Use /work-on {name}, or pick another name.")

    # 2. Minimal repo
    p.mkdir(parents=True)
    run("git", "init", "-q", "-b", "main", cwd=p)
    write(p / "README.md", f"# {name}\n\nNew project.\n")
    write(p / ".gitignore", ".scratch/\n")
    write(p / "src" / name / ".gitkeep", "")  # git doesn't track empty folders
    write(p / "CLAUDE.md", CLAUDE_MD.format(name=name))

    # 3. setup-skills defaults, copied from its own templates
    agents = p / "docs" / "agents"
    agents.mkdir(parents=True)
    shutil.copyfile(TEMPLATES / "issue-tracker-local.md", agents / "issue-tracker.md")
    shutil.copyfile(TEMPLATES / "triage-labels.md", agents / "triage-labels.md")
    shutil.copyfile(TEMPLATES / "domain.md", agents / "domain.md")
    print(f"Created repos/{name}")

    # 4. Push?
    push = args.push or ask_push()
    if push != "none":
        run("git", "add", "-A", cwd=p)
        run("git", "commit", "-q", "-m", "Initial project setup", cwd=p)

    if push == "github":
        run("gh", "repo", "create", name, "--private", "--source", ".", "--remote", "origin", "--push", cwd=p)
        # Push with gh's active account from now on (same fix as the home repo).
        run("git", "config", "credential.helper", "", cwd=p)
        run("git", "config", "--add", "credential.helper", "!gh auth git-credential", cwd=p)
    elif push == "gitlab":
        if not shutil.which("glab"):
            sys.exit("glab is not installed. The project is created and committed locally; "
                     "install glab, then create the remote.")
        # Private project in the personal namespace, created from the current repo.
        run("glab", "repo", "create", name, "--private", "--defaultBranch", "main", cwd=p)
        origin = subprocess.run(["git", "remote", "get-url", "origin"], cwd=p,
                                capture_output=True, text=True).stdout.strip()
        if not origin:
            sys.exit("GitLab project created, but no 'origin' remote was set. "
                     "Add it with: git remote add origin <url>")
        run("git", "push", "-u", "origin", "main", cwd=p)
    else:
        print("Not pushed; files left uncommitted.")

    if push != "none":
        origin = subprocess.run(["git", "remote", "get-url", "origin"], cwd=p,
                                capture_output=True, text=True).stdout.strip()
        print(f"Pushed to {push}: {origin}")
    print(f"Next: in a Claude chat opened on home, run /work-on {name}")


if __name__ == "__main__":
    main()
