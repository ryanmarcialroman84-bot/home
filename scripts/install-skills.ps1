# Links every skill in skills/<bucket>/<name>/ into .claude/skills/<name> so Claude Code loads it.
# Uses directory junctions (no admin or Developer Mode needed). Safe to re-run.
# Run after cloning, and after adding, renaming or removing a skill:
#   powershell -ExecutionPolicy Bypass -File scripts/install-skills.ps1

$ErrorActionPreference = 'Stop'
$root   = Split-Path -Parent $PSScriptRoot
$source = Join-Path $root 'skills'
$dest   = Join-Path $root '.claude\skills'

New-Item -ItemType Directory -Force -Path $dest | Out-Null

function Test-Link($path) {
    $item = Get-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue
    return $item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)
}

# Remove existing links (only links, never real folders), so renamed/removed skills disappear.
Get-ChildItem -LiteralPath $dest -Force | ForEach-Object {
    if (Test-Link $_.FullName) {
        cmd /c rmdir "$($_.FullName)" | Out-Null   # removes the junction only, not its target
    }
}

# Find skills: skills/<bucket>/<name>/SKILL.md
$skills = Get-ChildItem -LiteralPath $source -Directory | ForEach-Object {
    Get-ChildItem -LiteralPath $_.FullName -Directory |
        Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') }
}

$seen = @{}
foreach ($skill in $skills) {
    $name = $skill.Name
    if ($seen.ContainsKey($name)) {
        Write-Warning "Duplicate skill name '$name' in $($skill.FullName) and $($seen[$name]); skipped."
        continue
    }
    $seen[$name] = $skill.FullName
    $target = Join-Path $dest $name
    if (Test-Path -LiteralPath $target) {
        Write-Warning "$target exists and is a real folder, not a link; skipped. Move it into skills/ first."
        continue
    }
    cmd /c mklink /J "$target" "$($skill.FullName)" | Out-Null
    Write-Host "linked $name -> $($skill.FullName.Substring($root.Length + 1))"
}
Write-Host "Done: $($seen.Count) skills. Open a new chat (or reload the window) to pick them up."
