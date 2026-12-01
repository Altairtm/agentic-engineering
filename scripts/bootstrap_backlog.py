"""Turn backlog/backlog.yml into GitHub labels, milestones, epics and issues.

Usage:
  python scripts/bootstrap_backlog.py --check    # validate the backlog file
  python scripts/bootstrap_backlog.py --render   # regenerate docs/roadmap.md
  python scripts/bootstrap_backlog.py --apply    # create everything on GitHub (needs `gh`)

--apply is idempotent: existing labels, milestones and issues (matched by title) are reused.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "backlog" / "backlog.yml"
ROADMAP = ROOT / "docs" / "roadmap.md"
SIZES = {"S", "M", "L"}

LABELS = {
    "epic": ("5319e7", "Groups related issues"),
    "size:S": ("c2e0c6", "Less than 2 hours"),
    "size:M": ("fbca04", "About half a day"),
    "size:L": ("d93f0b", "One to two days"),
    "rule-proposal": ("0e8a16", "Turn a recurring finding into a deterministic check"),
    "agent:plan": ("1d76db", "Ask the planner agent to break this down"),
    "agent:build": ("1d76db", "Ask the builder agent to implement this"),
    "agent:auto-merge": ("b60205", "Allow auto-merge when all gates and review pass"),
    "agent:stop": ("000000", "Kill switch: agents ignore this item"),
}


def load() -> list[dict[str, Any]]:
    data = yaml.safe_load(BACKLOG.read_text(encoding="utf-8"))
    epics: list[dict[str, Any]] = data["epics"]
    return epics


def check(epics: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for epic in epics:
        for key in ("id", "title", "milestone", "summary", "issues"):
            if key not in epic:
                errors.append(f"epic {epic.get('id', '?')}: missing '{key}'")
        for issue in epic.get("issues", []):
            iid = issue.get("id", "?")
            if iid in seen:
                errors.append(f"duplicate issue id {iid}")
            seen.add(iid)
            if not str(iid).startswith(f"{epic.get('id')}-"):
                errors.append(f"{iid}: id must start with '{epic.get('id')}-'")
            if issue.get("size") not in SIZES:
                errors.append(f"{iid}: size must be one of {sorted(SIZES)}")
            for key in ("title", "body"):
                if not issue.get(key):
                    errors.append(f"{iid}: missing '{key}'")
    return errors


def render(epics: list[dict[str, Any]]) -> str:
    total = sum(len(e["issues"]) for e in epics)
    done = sum(1 for e in epics for i in e["issues"] if i.get("done"))
    lines = [
        "# Roadmap",
        "",
        "<!-- Generated from backlog/backlog.yml by scripts/bootstrap_backlog.py. Do not edit. -->",
        "",
        f"Progress: **{done}/{total}** issues done.",
        "",
        "## Epics",
        "",
        "| Epic | Title | Milestone | Issues | Done |",
        "|---|---|---|---|---|",
    ]
    for e in epics:
        n_done = sum(1 for i in e["issues"] if i.get("done"))
        lines.append(
            f"| {e['id']} | {e['title']} | {e['milestone']} | {len(e['issues'])} | {n_done} |"
        )
    lines += ["", "## Issues", "", "| ID | Epic | Title | Size | Status |", "|---|---|---|---|---|"]
    for e in epics:
        for i in e["issues"]:
            status = "✅ Done" if i.get("done") else "⬜ Todo"
            lines.append(f"| {i['id']} | {e['title']} | {i['title']} | {i['size']} | {status} |")
    return "\n".join(lines) + "\n"


def api(path: str, method: str = "GET", payload: dict[str, Any] | None = None) -> Any:
    """Call the GitHub REST API through `gh api` (REST only, no GraphQL)."""
    args = ["gh", "api", "-X", method, path]
    if payload is not None:
        args += ["--input", "-"]
    result = subprocess.run(
        args,
        input=json.dumps(payload) if payload is not None else None,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh api {method} {path} failed: {result.stdout}{result.stderr}")
    return json.loads(result.stdout) if result.stdout.strip() else None


def apply(epics: list[dict[str, Any]], repo: str) -> None:
    base = f"repos/{repo}"
    existing_labels = {lbl["name"] for lbl in api(f"{base}/labels?per_page=100")}
    for name, (color, desc) in LABELS.items():
        if name not in existing_labels:
            api(f"{base}/labels", "POST", {"name": name, "color": color, "description": desc})
            print(f"label: {name}")

    milestones = {m["title"]: m["number"] for m in api(f"{base}/milestones?state=all&per_page=100")}
    for title in dict.fromkeys(e["milestone"] for e in epics):
        if title not in milestones:
            milestones[title] = api(f"{base}/milestones", "POST", {"title": title})["number"]
            print(f"milestone: {title}")

    by_title: dict[str, int] = {}
    page = 1
    while batch := api(f"{base}/issues?state=all&per_page=100&page={page}"):
        by_title.update({i["title"]: i["number"] for i in batch if "pull_request" not in i})
        page += 1

    def ensure(title: str, body: str, labels: list[str], milestone: str) -> int:
        if title in by_title:
            return by_title[title]
        payload = {
            "title": title,
            "body": body,
            "labels": labels,
            "milestone": milestones[milestone],
        }
        number: int = api(f"{base}/issues", "POST", payload)["number"]
        by_title[title] = number
        print(f"issue #{number}: {title}")
        return number

    for epic in epics:
        children: list[tuple[int, bool]] = []
        for issue in epic["issues"]:
            body = (
                f"{issue['body']}\n\n**Epic:** {epic['id']} {epic['title']} · **ID:** {issue['id']}"
            )
            title = f"[{issue['id']}] {issue['title']}"
            number = ensure(title, body, [f"size:{issue['size']}"], epic["milestone"])
            children.append((number, bool(issue.get("done"))))
            if issue.get("done"):
                api(f"{base}/issues/{number}", "PATCH", {"state": "closed"})

        tasks = "\n".join(f"- [{'x' if d else ' '}] #{n}" for n, d in children)
        epic_body = f"{epic['summary']}\n\n### Issues\n{tasks}"
        epic_title = f"[{epic['id']}] Epic: {epic['title']}"
        epic_number = ensure(epic_title, epic_body, ["epic"], epic["milestone"])
        api(f"{base}/issues/{epic_number}", "PATCH", {"body": epic_body})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--render", action="store_true")
    group.add_argument("--apply", action="store_true")
    parser.add_argument("--repo", default="Altairtm/agentic-engineering")
    args = parser.parse_args()

    epics = load()
    errors = check(epics)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if args.check:
        if ROADMAP.exists() and ROADMAP.read_text(encoding="utf-8") != render(epics):
            print("docs/roadmap.md is stale: run --render", file=sys.stderr)
            return 1
        print("backlog ok")
    elif args.render:
        ROADMAP.write_text(render(epics), encoding="utf-8")
        print(f"wrote {ROADMAP.relative_to(ROOT)}")
    else:
        apply(epics, args.repo)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
