"""Portable hygiene, JSON validity, secret leak check, and relative Markdown link checker."""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORBIDDEN = [
    re.compile("F:\\\\New" + " folder", re.I),
    re.compile("C:\\\\Users\\\\Sky" + "tron", re.I),
    re.compile("quadvexa@" + "gmail\\.com", re.I),
    re.compile("sh" + "pat_[A-Za-z0-9]{16,}|gh" + "p_[A-Za-z0-9]{20,}|re_" + "[A-Za-z0-9_]{16,}|AIza[0-9A-Za-z-_]{20,}"),
]


def main() -> int:
    md_files = sorted(ROOT.rglob("*.md"))
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    broken, hits = [], []
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or ".git" in f.parts:
            continue
        if f.suffix.lower() in {".md", ".py", ".json", ".yml", ".yaml", ".txt"}:
            txt = f.read_text(encoding="utf-8", errors="ignore")
            for pat in FORBIDDEN:
                if pat.search(txt):
                    hits.append((str(f.relative_to(ROOT)), pat.pattern))
            if f.suffix.lower() == ".json":
                json.loads(txt)
    for md in md_files:
        txt = md.read_text(encoding="utf-8")
        for m in link_re.finditer(txt):
            tgt = (m.group(1) or "").strip()
            if not tgt or tgt.startswith(("http://", "https://", "mailto:", "#")):
                continue
            p_only = tgt.split("#", 1)[0]
            if p_only and not (md.parent / p_only).resolve().exists():
                broken.append((str(md.relative_to(ROOT)), tgt))
    assert not hits, f"Forbidden patterns: {hits}"
    assert not broken, f"Broken Markdown links: {broken}"
    print(json.dumps({"status": "PASS", "mdFiles": len(md_files), "brokenLinks": 0, "forbiddenHits": 0}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
