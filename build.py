"""Build the portfolio: content.toml + templates/index.html -> dist/."""

import shutil
import sys
import tomllib
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).parent
DIST = ROOT / "dist"

REQUIRED = {
    "site": ["title", "description"],
    "person": ["name", "headline", "intro", "email", "linkedin"],
    "case": ["title", "steps"],
    "jobs": ["company", "role", "dates", "points"],
    "skills": ["name", "items"],
    "languages": ["name", "greeting", "code"],
    "projects": ["name", "text", "url"],
    "education": ["name", "dates"],
}


def find_problems(content: dict) -> list[str]:
    """Return a readable message for each missing section or field."""
    problems = []
    for section, fields in REQUIRED.items():
        if section not in content:
            problems.append(f"[{section}] is missing")
            continue
        value = content[section]
        entries = value if isinstance(value, list) else [value]
        for number, entry in enumerate(entries, start=1):
            for field in fields:
                if field not in entry:
                    problems.append(f"[{section}] entry {number} has no '{field}'")
    return problems


def render(content: dict) -> str:
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=True,
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    return env.get_template("index.html").render(**content)


def build() -> None:
    content = tomllib.loads((ROOT / "content.toml").read_text(encoding="utf-8"))
    problems = find_problems(content)
    if problems:
        sys.exit("content.toml needs fixing:\n  " + "\n  ".join(problems))

    html = render(content)
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(ROOT / "static", DIST)
    (DIST / "index.html").write_text(html, encoding="utf-8")
    print(f"Built {DIST / 'index.html'}")


if __name__ == "__main__":
    build()
