#!/usr/bin/env python3
"""Structural lint for the Thesis OS plugin.

Checks that manifests parse, every skill/agent/command/profile has valid front matter,
names match their file locations, descriptions are usable for triggering, README commands
exist, profiles declare a valid discipline family, and the dashboard template still has its
data marker.

Run from the repo root:  python3 scripts/lint.py
Exit code 1 on any error. Warnings do not fail the build.
"""
import json, os, re, glob, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VALID_FAMILIES = {"stem", "social", "life", "humanities"}
VALID_COMPLETENESS = {"reference", "partial", "draft"}
errors, warnings = [], []


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, None
    meta = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith((" ", "\t", "-")):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def main():
    for f in (".claude-plugin/marketplace.json", ".claude-plugin/plugin.json"):
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            errors.append(f"{f}: missing")
            continue
        try:
            json.load(open(p))
        except Exception as e:
            errors.append(f"{f}: invalid JSON — {e}")

    skill_names, command_names = set(), set()

    for p in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))):
        d = os.path.basename(os.path.dirname(p))
        meta, body = front_matter(p)
        if not meta:
            errors.append(f"skill {d}: no front matter")
            continue
        if meta.get("name") != d:
            errors.append(f"skill {d}: name '{meta.get('name')}' does not match directory")
        desc = meta.get("description", "")
        if len(desc) < 80:
            errors.append(f"skill {d}: description too short to trigger reliably ({len(desc)})")
        if len(desc) > 1024:
            errors.append(f"skill {d}: description exceeds 1024 characters")
        if len((body or "").strip()) < 600:
            warnings.append(f"skill {d}: body is thin ({len(body or '')} chars)")
        skill_names.add(d)

    for p in sorted(glob.glob(os.path.join(ROOT, "agents", "*.md"))):
        b = os.path.basename(p)[:-3]
        if b.startswith("_"):
            continue
        meta, body = front_matter(p)
        if not meta:
            errors.append(f"agent {b}: no front matter")
            continue
        if meta.get("name") != b:
            errors.append(f"agent {b}: name does not match filename")
        if not meta.get("description"):
            errors.append(f"agent {b}: no description")
        if not meta.get("model"):
            warnings.append(f"agent {b}: no model declared — will inherit")

    for p in sorted(glob.glob(os.path.join(ROOT, "commands", "*.md"))):
        b = os.path.basename(p)[:-3]
        meta, _ = front_matter(p)
        if not meta or not meta.get("description"):
            errors.append(f"command {b}: missing front matter or description")
        command_names.add(b)

    readme = os.path.join(ROOT, "README.md")
    if os.path.exists(readme):
        for c in set(re.findall(r"`/([a-z][a-z-]*)", open(readme, encoding="utf-8").read())):
            if c not in command_names and c not in {"plugin"}:
                errors.append(f"README documents /{c} but no command file exists")

    for p in sorted(glob.glob(os.path.join(ROOT, "profiles", "*.md"))):
        b = os.path.basename(p)
        if b.startswith("PROFILE_SCHEMA"):
            continue
        meta, body = front_matter(p)
        if not meta:
            errors.append(f"profile {b}: no front matter")
            continue
        for k in ("profile", "citation_style", "discipline_family", "completeness"):
            if k not in meta:
                errors.append(f"profile {b}: missing '{k}'")
        fam = meta.get("discipline_family")
        if fam and fam not in VALID_FAMILIES:
            errors.append(f"profile {b}: discipline_family '{fam}' not one of {sorted(VALID_FAMILIES)}")
        comp = meta.get("completeness")
        if comp and comp not in VALID_COMPLETENESS:
            errors.append(f"profile {b}: completeness '{comp}' not one of {sorted(VALID_COMPLETENESS)}")
        if body and b != "_template.md":
            rules = [l for l in body.split("\n") if re.match(r"^\s*-\s+\S.*:", l)]
            unsourced = [l for l in rules if "[source:" not in l]
            if unsourced:
                warnings.append(
                    f"profile {b}: {len(unsourced)} rule(s) without a [source: ...] tag "
                    f"— these are advisory only")

    dash = os.path.join(ROOT, "templates", "dashboard.html")
    if os.path.exists(dash):
        t = open(dash, encoding="utf-8").read()
        if "__THESIS_DATA__" not in t:
            errors.append("templates/dashboard.html: data marker __THESIS_DATA__ is gone")
        if "<title>" not in t:
            errors.append("templates/dashboard.html: no <title>")
    else:
        errors.append("templates/dashboard.html: missing")

    for f in ("README.md", "POLICY.md", "LICENSE", "CONTRIBUTING.md", "PRD.md",
              "profiles/PROFILE_SCHEMA.md", "agents/_SHARED.md",
              "templates/THESIS_CONTEXT.md", "templates/THESIS_STATE.md",
              "templates/DIRECTIVES.md", "templates/findings.schema.md"):
        if not os.path.exists(os.path.join(ROOT, f)):
            errors.append(f"{f}: missing")

    print(f"skills={len(skill_names)}  commands={len(command_names)}  "
          f"agents={len(glob.glob(os.path.join(ROOT,'agents','*.md')))-1}  "
          f"profiles={len(glob.glob(os.path.join(ROOT,'profiles','*.md')))-1}")
    if warnings:
        print(f"\n{len(warnings)} warning(s):")
        for w in warnings:
            print("  !", w)
    if errors:
        print(f"\n{len(errors)} error(s):")
        for e in errors:
            print("  x", e)
        return 1
    print("\nOK — no errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
