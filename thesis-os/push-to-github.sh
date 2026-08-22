#!/usr/bin/env bash
# Push Thesis OS to GitHub.
#
# First create an EMPTY repository at https://github.com/new named  thesis-os
# (no README, no .gitignore, no licence — this repo already has them).
#
# Then run:   bash push-to-github.sh <your-github-username>
set -euo pipefail

USER="${1:-}"
if [ -z "$USER" ]; then
  echo "usage: bash push-to-github.sh <your-github-username>" >&2
  exit 1
fi

cd "$(dirname "$0")"

# point the plugin manifests at the real owner
for f in .claude-plugin/marketplace.json .claude-plugin/plugin.json README.md; do
  [ -f "$f" ] && sed -i.bak "s|edgarjoshua22|$USER|g" "$f" && rm -f "$f.bak"
done

python3 scripts/lint.py

[ -d .git ] || git init -q
git add -A
git commit -q -m "Thesis OS v1.0.0" || echo "nothing new to commit"
git branch -M main
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$USER/thesis-os.git"
git push -u origin main

echo
echo "Done. Anyone can now install it with:"
echo "  /plugin marketplace add $USER/thesis-os"
echo "  /plugin install thesis-os"
