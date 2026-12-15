import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


sources = {"database-skills": "database-skills", "planetscale-skills": "skills"}
changes = []
for directory, repo in sources.items():
    before = git("rev-parse", f"HEAD:{directory}")
    after = git("-C", directory, "rev-parse", "HEAD")
    if before != after:
        url = f"https://github.com/planetscale/{repo}/compare/{before}...{after}"
        changes.append(f"* Update [{repo}]({url}) from `{before[:7]}` to `{after[:7]}`.")

if not changes:
    if not git("status", "--porcelain", "--", "skills"):
        print("Skills are up to date.")
        raise SystemExit(0)
    changes.append("* Refresh bundled skills from the pinned commits.")

manifest = Path(".release-please-manifest.json")
versions = json.loads(manifest.read_text())
current = versions["."]
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", current):
    raise SystemExit(f"Expected a stable release version, got {current}")
prefix, patch = current.rsplit(".", 1)
version = f"{prefix}.{int(patch) + 1}"

plugins = [Path("plugin.json"), Path(".github/plugin/plugin.json")]
files = {path: json.loads(path.read_text()) for path in plugins}
for path, plugin in files.items():
    if plugin["version"] != current:
        raise SystemExit(f"{path} version does not match {manifest}")
    plugin["version"] = version

changelog = Path("CHANGELOG.md")
history = changelog.read_text()
if not history.startswith("# Changelog\n"):
    raise SystemExit("Unexpected changelog heading")
compare = f"https://github.com/planetscale/vscode-agent-plugin/compare/v{current}...v{version}"
date = datetime.now(timezone.utc).date()
notes = f"## [{version}]({compare}) ({date})\n\n### Skills\n\n" + "\n".join(changes)

versions["."] = version
files[manifest] = versions
for path, data in files.items():
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
changelog.write_text("# Changelog\n\n" + notes + "\n\n" + history.split("\n", 1)[1].lstrip())

with open(os.environ["GITHUB_OUTPUT"], "a") as output:
    print(f"version={version}", file=output)
    print(f"notes<<EOF\n{notes}\nEOF", file=output)
