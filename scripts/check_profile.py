#!/usr/bin/env python3
"""Validate canonical profile.json against public/index.html and render GitHub README."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE_PATH = ROOT / "profile.json"
INDEX_HTML_PATH = ROOT / "public" / "index.html"


def parse_ym(value: str) -> tuple[int, int]:
    parts = value.split("-")
    if len(parts) != 2:
        raise ValueError(f"Expected YYYY-MM date, got {value!r}")
    return int(parts[0]), int(parts[1])


def validate_profile(profile: dict, html: str, today: dt.date | None = None) -> list[str]:
    errors: list[str] = []
    today = today or dt.date.today()
    current_ym = (today.year, today.month)

    bio = profile.get("github_bio", "")
    if not bio or len(bio) > 160:
        errors.append(f"github_bio must be 1..160 chars (got {len(bio)})")

    links = profile.get("links", {})
    for key in ("github", "linkedin", "email"):
        val = links.get(key, "")
        if not val or val not in html:
            errors.append(f"Missing contact link {key!r} ({val!r}) in public/index.html")

    for cert in profile.get("certifications", []):
        code = cert["code"]
        if code not in html:
            errors.append(f"Active certification {code!r} missing from public/index.html")
        expires = cert.get("expires")
        if expires:
            exp_ym = parse_ym(expires)
            if exp_ym < current_ym:
                errors.append(
                    f"Certification {code!r} expired in {expires} (current: {today:%Y-%m})"
                )

    for proj in profile.get("featured_projects", []):
        url = proj["repo_url"]
        if url not in html:
            errors.append(f"Featured project URL {url!r} missing from public/index.html")

    for item in profile.get("systems_tooling", []):
        for r in item.get("repos", []):
            url = r["repo_url"]
            if url not in html:
                errors.append(f"Systems/tooling URL {url!r} missing from public/index.html")

    html_lower = html.lower()
    for slug in profile.get("excluded_slugs", []):
        if slug.lower() in html_lower:
            errors.append(f"Excluded slug {slug!r} found in public/index.html")

    return errors


def render_github_readme(profile: dict) -> str:
    links = profile["links"]
    lines = [
        f"### {profile['name']}",
        "",
        f"**{profile['positioning']}** — {profile['location']}  ",
        f"{profile['education']} · {profile['previous_role']}",
        "",
        profile["summary"],
        "",
        "#### Selected Projects",
        "",
    ]

    for proj in profile["featured_projects"]:
        entry = f"- **[{proj['slug']}]({proj['repo_url']})** — {proj['description']}"
        extra_links = proj.get("links") or []
        if extra_links:
            joined = " · ".join(f"[{l['label']}]({l['url']})" for l in extra_links)
            entry += f" ({joined})"
        lines.append(entry)

    lines.extend(["", "#### Systems & Tooling", ""])

    for item in profile["systems_tooling"]:
        repo_md = " & ".join(f"**[{r['slug']}]({r['repo_url']})**" for r in item["repos"])
        lines.append(f"- {repo_md} — {item['description']}")

    lines.extend([
        "",
        "---",
        "",
        (
            f"[carloflores.com]({links['website']}) · "
            f"[LinkedIn]({links['linkedin']}) · "
            f"[{links['email']}](mailto:{links['email']})"
        ),
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate profile.json and render GitHub README.")
    parser.add_argument(
        "--render-github-readme",
        metavar="PATH",
        help="Write rendered GitHub profile README to PATH (or '-' for stdout).",
    )
    args = parser.parse_args()

    profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    html = INDEX_HTML_PATH.read_text(encoding="utf-8")

    errors = validate_profile(profile, html)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    if args.render_github_readme:
        rendered = render_github_readme(profile)
        if args.render_github_readme == "-":
            sys.stdout.write(rendered)
        else:
            out_path = Path(args.render_github_readme)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(rendered, encoding="utf-8")

    print("profile.json validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
