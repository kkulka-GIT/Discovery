"""Offline repository checks. Run with Python 3.10+ from the project root."""
from datetime import date
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import parse_qs, unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/kkulka-GIT/Discovery"
SKIP = {".git", "node_modules", ".venv", "_site", "__pycache__"}
SECTIONS = [
    ("Problem",), ("Przypadek użycia", "Use case"), ("Propozycje", "Proposals"),
    ("Ograniczenia", "Limitations"), ("Otwarte pytania", "Open questions"),
    ("Weryfikacja", "Evaluation"), ("Historia", "History")
]
STAGES = {"idea", "hypothesis", "experiment", "prototype", "verified"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_entry(meta, text, slug):
    match = re.fullmatch(r"(\d{4})-[a-z0-9]+(?:-[a-z0-9]+)*", slug)
    require(match and match[1] != "0000", f"Bad discovery directory: {slug}")
    require(isinstance(meta, dict) and {"id", "title", "stage", "updated", "evidence"} <= meta.keys(),
            f"{slug}: missing metadata")
    require(meta["id"] == "D-" + match[1], f"{slug}: id does not match directory")
    require(meta["stage"] in STAGES, f"{slug}: unknown stage")
    title = meta["title"]
    require(isinstance(title, str) and title.strip() and text.splitlines()[0] == "# " + title,
            f"{slug}: title must match heading")
    stamp = date.fromisoformat(meta["updated"])
    require(stamp.isoformat() == meta["updated"], f"{slug}: use YYYY-MM-DD")
    require(isinstance(meta["evidence"], list) and all(
        isinstance(x, str) and x.strip() for x in meta["evidence"]), f"{slug}: invalid evidence")
    require(meta["stage"] != "verified" or meta["evidence"], f"{slug}: verified needs evidence")
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    blocks = dict(zip(parts[1::2], parts[2::2]))
    for names in SECTIONS:
        require(any(blocks.get(name, "").strip() for name in names), f"{slug}: missing {names[0]}")
    history = blocks.get("Historia", "") + blocks.get("History", "")
    require(meta["updated"] in history, f"{slug}: add dated history")
    require("English heading —" not in text, f"{slug}: replace the template text")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path, self.ids, self.refs, self.tags = path, set(), [], []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()
        for tag in ["html", "title", "h1", "main"]:
            require(self.tags.count(tag) == 1, f"{path}: expected one {tag}")

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        a = dict(attrs)
        if "id" in a:
            require(a["id"] and a["id"] not in self.ids, f"{self.path}: invalid or repeated id")
            self.ids.add(a["id"])
        if tag == "html":
            require(a.get("lang") in {"pl", "en"}, f"{self.path}: missing lang")
        if tag == "img":
            require("alt" in a, f"{self.path}: image without alt")
        if tag == "a":
            require(a.get("href"), f"{self.path}: empty link")
        for key in ["href", "src"]:
            if key in a:
                self.refs.append(a[key])
        for key in ["aria-labelledby", "aria-describedby", "for"]:
            self.refs.extend("#" + name for name in a.get(key, "").split())


def check_link(source, ref, pages):
    label = f"{source.relative_to(ROOT)} -> {ref}"
    parsed = urlsplit(ref)
    if ref == REPO or ref.startswith(REPO + "/"):
        suffix = ref[len(REPO):].strip("/")
        if suffix in {"", "discussions", "issues", "tree/main"}:
            return
        if suffix.startswith("issues/new?"):
            filename = parse_qs(parsed.query).get("template", [""])[0]
            require(re.fullmatch(r"[a-z0-9-]+\.yml", filename), label)
            target = ROOT / ".github/ISSUE_TEMPLATE" / filename
        else:
            require(suffix.startswith("blob/main/"), label)
            target = ROOT / unquote(parsed.path.split("/blob/main/", 1)[1])
    elif parsed.scheme or parsed.netloc:
        require(parsed.scheme == "https" and parsed.hostname and not parsed.username, label)
        return
    else:
        require(not parsed.path.startswith("/") and ref.strip(), label)
        target = source.parent / unquote(parsed.path) if parsed.path else source
    target = target.resolve()
    require(target.is_relative_to(ROOT) and target.is_file(), label)
    require(not (set(target.relative_to(ROOT).parts) & SKIP), label)
    if parsed.fragment:
        fragment = unquote(parsed.fragment)
        if target in pages:
            require(fragment in pages[target].ids, label)
        elif target.suffix == ".md":
            heads = re.findall(r"^#+ (.*)$", target.read_text(encoding="utf-8"), flags=re.M)
            require(any(re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") == fragment for h in heads), label)


def main():
    for path in ["README.md", "README.en.md", "MANIFESTO.md", "AGENTS.md", "ROADMAP.md",
                 "SECURITY.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "LICENSE",
                 "LICENSES/MIT.txt", "LICENSES/CC-BY-4.0.txt", ".github/PULL_REQUEST_TEMPLATE.md",
                 "docs/index.html", "docs/en.html", "discoveries/_template/discovery.json",
                 "discoveries/_template/README.md", "discoveries/README.md", "research/README.md",
                 "experiments/README.md", "prototypes/README.md", "docs/README.md"]:
        require((ROOT / path).is_file() and (ROOT / path).stat().st_size, f"Missing {path}")
    docs, pages, links = [], {}, []
    for path in sorted(ROOT.rglob("*")):
        if set(path.relative_to(ROOT).parts) & SKIP or not path.is_file():
            continue
        require(not path.is_symlink(), f"Unexpected link: {path}")
        if path.suffix not in {".md", ".css", ".html", ".svg", ".yml", ".json"}:
            continue
        text = path.read_text(encoding="utf-8")
        require(text.strip() and not re.search(r"^(<{7}|>{7}) ", text, re.M), f"Empty or conflict: {path}")
        if path.suffix == ".md":
            docs.append(path)
            require(re.match(r"^# .+", text) or path.name == "PULL_REQUEST_TEMPLATE.md", f"{path}: missing title")
            require(text.count("```") % 2 == 0, f"{path}: unclosed code block")
            links.extend((path, x) for x in re.findall(r"\]\(([^)\s]+)\)", text))
        elif path.suffix == ".html":
            pages[path] = Page(path)
            links.extend((path, x) for x in pages[path].refs)
        elif path.suffix == ".css":
            links.extend((path, x.strip("\"'")) for x in re.findall(r"url\(([^)]+)\)", text))
        elif path.suffix == ".svg":
            svg = ElementTree.fromstring(text)
            ids = {el.get("id") for el in svg.iter() if el.get("id")}
            for el in svg.iter():
                require(not el.tag.endswith(("script", "foreignObject")), f"{path}: active SVG")
                if "href" in el.attrib:
                    require(el.get("href").startswith("#") and el.get("href")[1:] in ids, f"{path}: SVG reference")
        elif path.suffix == ".json":
            json.loads(text)
    require(pages[ROOT / "docs/index.html"].ids == pages[ROOT / "docs/en.html"].ids, "PL/EN anchors differ")
    index = (ROOT / "discoveries/README.md").read_text(encoding="utf-8")
    seen = set()
    for folder in sorted((ROOT / "discoveries").iterdir()):
        if not folder.is_dir() or folder.name == "_template":
            continue
        meta = json.loads((folder / "discovery.json").read_text(encoding="utf-8"))
        card = (folder / "README.md").read_text(encoding="utf-8")
        validate_entry(meta, card, folder.name)
        require(meta["id"] not in seen, f"Duplicate ID: {meta['id']}")
        seen.add(meta["id"])
        require(f"({folder.name}/README.md)" in index, f"Add {folder.name} to the index")
        for ref in meta["evidence"]:
            dest = (folder / ref).resolve()
            require(dest.is_relative_to(ROOT) and dest.is_file() and dest.stat().st_size, f"Missing evidence {ref}")
            links.append((folder / "discovery.json", ref))
    require(seen, "No discoveries")
    for path, ref in links:
        check_link(path, ref, pages)
    print(f"OK: {len(docs)} Markdown files, {len(pages)} HTML pages, {len(links)} references, {len(seen)} discoveries.")
    print("Links checked offline against paths, fragments, issue templates and URL structure. No HTTP requests.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, IndexError, ElementTree.ParseError) as err:
        sys.exit(f"Check failed: {err}")
