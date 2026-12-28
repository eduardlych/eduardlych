"""Offline smoke tests for the profile, case studies and preserved project links."""
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
OWNER = "eduardlych"
PROJECTS = {
    "luna-mobile-robot",
    "keyboard-robot-vision",
    "regbot-control-systems",
    "ecocar-electronics",
    "fpga-digital-design",
    "wind-turbine-control",
}
OWNED_REPOS = PROJECTS | {OWNER, "Lab3-Digital"}


def links(doc):
    for line in doc.read_text(encoding="utf-8").splitlines():
        for md, html in re.findall(r'\]\(([^ )]+)\)|(?:src|href)="([^"]+)"', line):
            yield urlsplit(md or html)


def main():
    profile = ROOT / "README.md"
    errors = []
    featured = set()
    checked = 0
    projects = ROOT / "projects"
    docs = [profile, *sorted(projects.rglob("*.md")), *sorted(projects.rglob("*.html"))]
    for doc in docs:
        for url in links(doc):
            path = unquote(url.path)
            if not path:
                continue
            if not url.netloc:
                target = doc.parent / path
            elif url.netloc in {"github.com", "raw.githubusercontent.com"}:
                parts = path.strip("/").split("/")
                if len(parts) < 2:
                    continue
                owner, repo = parts[:2]
                if repo in OWNED_REPOS and owner != OWNER:
                    errors.append(f"{doc.relative_to(ROOT)} links to unexpected owner {owner}/{repo}")
                    continue
                if owner != OWNER:
                    continue
                if doc == profile:
                    featured.add(repo)
                if repo != OWNER:
                    continue

                # The profile repository has the same name as its owner.
                if url.netloc == "raw.githubusercontent.com" and parts[2:3] == ["main"]:
                    target = ROOT.joinpath(*parts[3:])
                elif parts[2:4] in (["blob", "main"], ["tree", "main"]):
                    target = ROOT.joinpath(*parts[4:])
                elif parts[2:4] == ["actions", "workflows"]:
                    target = ROOT.joinpath(".github", "workflows", *parts[4:])
                else:
                    continue
            else:
                continue
            checked += 1
            if not target.resolve().is_relative_to(ROOT) or not target.exists():
                errors.append(f"{doc.relative_to(ROOT)} links to missing {path}")
    if PROJECTS - featured:
        errors.append("Missing project links: " + ", ".join(sorted(PROJECTS - featured)))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {checked} local paths in {len(docs)} documents and all {len(PROJECTS)} project references.")


if __name__ == "__main__":
    main()
