# Push Thesis OS to GitHub (Windows PowerShell).
#
# First create an EMPTY repository at https://github.com/new named  thesis-os
# (no README, no .gitignore, no licence - this repo already has them).
#
# Then run:   .\push-to-github.ps1 -User <your-github-username>

param([Parameter(Mandatory=$true)][string]$User)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

foreach ($f in @(".claude-plugin/marketplace.json", ".claude-plugin/plugin.json", "README.md")) {
  if (Test-Path $f) {
    (Get-Content $f -Raw).Replace("edgarjoshua22", $User) | Set-Content $f -NoNewline
  }
}

if (Get-Command python -ErrorAction SilentlyContinue) { python scripts/lint.py }

if (-not (Test-Path ".git")) { git init -q }
git add -A
git commit -q -m "Thesis OS v1.0.0"
git branch -M main
git remote remove origin 2>$null
git remote add origin "https://github.com/$User/thesis-os.git"
git push -u origin main

Write-Host ""
Write-Host "Done. Anyone can now install it with:"
Write-Host "  /plugin marketplace add $User/thesis-os"
Write-Host "  /plugin install thesis-os"
