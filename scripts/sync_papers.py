"""Sync the Research page with the papers.

Usage: python3 scripts/sync_papers.py --src DIR
DIR is a clone of Ruwad-io/papers, with one folder per paper (a folder may also
carry the "paper-" prefix of the former repositories). For each paper listed in content/papers.json it
looks in paper/ and then at the repository root. It reads the title from main.tex (or from a "title" key in content/papers.json, for papers whose title block is unusual), the page count from main.pdf and the date of
the last commit, copies main.pdf to public/papers/<slug>.pdf, renders its first
page to public/papers/<slug>.png, and writes content/papers.lock.json.
A checkout with a main.pdf that is not in content/papers.json is added at the
end, so a new paper appears on the site before its notes are written.
Needs pdfinfo and pdftoppm (poppler-utils).
"""
import argparse, json, re, shutil, subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONTHS = "January February March April May June July August September October November December".split()

SYMBOLS = {r"\F": "𝔽", r"\R": "ℝ", r"\max": "max", r"\min": "min", r"\le": "≤", r"\ge": "≥",
           r"\oplus": "⊕", r"\vee": "∨", r"\wedge": "∧", r"\infty": "∞", r"\cdot": "·", r"\,": " "}


def braced(s, i):
    """Return (content, end) of the {...} group starting at s[i] == '{'."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    raise ValueError("unbalanced braces")


def script(m):
    tag = "sub" if m.group(1) == "_" else "sup"
    return f"<{tag}>{m.group(2) or m.group(3)}</{tag}>"


def math(s):
    for k in sorted(SYMBOLS, key=len, reverse=True):
        s = s.replace(k, SYMBOLS[k])
    s = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", s)
    s = re.sub(r"([_^])(?:\{([^}]*)\}|(\w))", script, s)
    return s.replace("-", "−")


def tex_to_html(s):
    s = s.replace("\\\\", " ").replace("~", " ")
    s = re.sub(r"\\emph\{([^}]*)\}", r"<i>\1</i>", s)
    s = re.sub(r"\$([^$]*)\$", lambda m: math(m.group(1)), s)
    s = s.replace("---", "—").replace("--", "–")
    return re.sub(r"\s+", " ", s).strip()


def title(tex):
    i = tex.index("\\title") + len("\\title")
    if tex[i] == "[":
        depth = 0
        for j in range(i, len(tex)):
            depth += tex[j] == "["
            depth -= tex[j] == "]"
            if depth == 0:
                i = j + 1
                break
    return tex_to_html(braced(tex, tex.index("{", i))[0])


def find(src, repo):
    for name in (repo, repo.removeprefix("paper-")):
        for folder in (src / name / "paper", src / name):
            if all((folder / f).is_file() for f in ("main.tex", "main.pdf")):
                return folder
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, type=Path)
    a = ap.parse_args()
    notes = json.loads((ROOT / "content/papers.json").read_text())
    out_dir = ROOT / "public/papers"
    out_dir.mkdir(parents=True, exist_ok=True)
    old = json.loads((ROOT / "content/papers.lock.json").read_text()) if (ROOT / "content/papers.lock.json").exists() else {}
    lock = {}
    papers = list(notes["papers"])
    known = {p["repo"].removeprefix("paper-") for p in papers}
    for d in sorted(a.src.iterdir()):  # a new paper repo shows up even before it has notes
        name = d.name.removeprefix("paper-")
        if (d / "main.pdf").exists() and name not in known:
            papers.append({"repo": d.name, "slug": name})
            known.add(name)
    for p in papers:
        d = find(a.src, p["repo"])
        if d is None:  # not fetched: keep the version already on the site
            if p["slug"] in old:
                lock[p["slug"]] = old[p["slug"]]
            print(f"::warning::{p['repo']}: not fetched, keeping the published version")
            continue
        pdf = d / "main.pdf"
        info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
        day = subprocess.run(["git", "-C", str(d), "log", "-1", "--format=%cs", "--", "main.tex", "main.pdf"],
                             capture_output=True, text=True).stdout.strip()
        commit = subprocess.run(["git", "-C", str(d), "log", "-1", "--format=%h", "--", "."], capture_output=True, text=True).stdout.strip()
        y, m, dd = map(int, day.split("-")) if day else (date.today().year, date.today().month, date.today().day)
        shutil.copyfile(pdf, out_dir / f"{p['slug']}.pdf")
        subprocess.run(["pdftoppm", "-png", "-f", "1", "-l", "1", "-singlefile", "-scale-to-x", "640", "-scale-to-y", "-1",
                        str(pdf), str(out_dir / p["slug"])], check=True)
        lock[p["slug"]] = dict(title=p.get("title") or title(pdf.with_suffix(".tex").read_text()), pages=pages,
                               updated=f"{dd} {MONTHS[m - 1]} {y}", iso=f"{y:04d}-{m:02d}-{dd:02d}", commit=commit)
        print(f"{p['slug']}: {pages} pp, {lock[p['slug']]['updated']}, {lock[p['slug']]['title']}")
    for f in out_dir.iterdir():  # drop the files of a paper that is gone
        if f.is_file() and f.stem not in lock and f.name != "lock.json":
            f.unlink()
    (ROOT / "content/papers.lock.json").write_text(json.dumps(lock, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
