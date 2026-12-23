"""Generate the static pages of ruwad.io.

Run:  python3 scripts/build.py   (then `npm run build` bundles them with Vite)
Each page is written to <slug>/index.html, so URLs stay clean: /research/, /about/ ...
"""
import json
import os


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ruwad.io"
MAIL = "contact@ruwad.io"
WORK = f"mailto:{MAIL}?subject=Working%20with%20Ruwad"

NAV = [("Research", "/research/"), ("Technology", "/technology/"), ("Society", "/society/"), ("About", "/about/")]

ICON = {
    "research": '<path d="M10 .5 12.3 4.6 16.7 3.3 15.4 7.7 19.5 10 15.4 12.3 16.7 16.7 12.3 15.4 10 19.5 7.7 15.4 3.3 16.7 4.6 12.3.5 10 4.6 7.7 3.3 3.3 7.7 4.6Z" fill="{c}"/>',
    "technology": '<rect x="4" y="4" width="12" height="12" fill="{c}"/>',
    "society": '<circle cx="10" cy="10" r="6" fill="none" stroke="{c}" stroke-width="2.6"/>',
    "plan": '<circle cx="10" cy="10" r="6" fill="none" stroke="{c}" stroke-width="2.6" stroke-dasharray="3 3"/>',
    "paper": '<path d="M5 2.5H12L15.5 6V17.5H5Z" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>',
}


def icon(kind, size=14, c="#D5A43A"):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 20 20" aria-hidden="true">{ICON[kind].format(c=c)}</svg>'


def head(title, desc, path):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="/logo-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#13203F">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ruwad">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/og.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..700&amp;family=Amiri:wght@400;700&amp;family=Fraunces:ital,opsz,wght@0,9..144,300..500;1,9..144,300..400&amp;family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip ui" href="#main">Skip to content</a>
"""


def header(current):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{name}</a>' for name, href in NAV)
    return f"""<header class="w ui top">
<a class="brand" href="/" aria-label="Ruwad, home"><img src="/logo-light.svg" alt="" width="44" height="44"><span>Ruwad</span></a>
<nav class="nav" aria-label="Main">{links}<a class="btn" href="{WORK}">Work with us</a></nav>
</header>"""


def footer():
    work = "".join(f'<p class="ui"><a href="{h}">{n}</a></p>' for n, h in NAV[:3] + [("White paper", "/white-paper/")])
    return f"""<footer class="dark">
<div class="w" style="position:relative;padding-top:88px;padding-bottom:56px">
<div class="foot">
<div><p class="ar" style="font-size:44px">رُوَّاد</p><p class="ui mute" style="margin-top:14px;font-size:15px;max-width:30ch">Ruwad means “pioneers”, a name we try to deserve. A small R&amp;D lab for research, open tools and projects with people, since 2023.</p></div>
<div><p class="ui mute" style="margin-bottom:14px">Work</p>{work}</div>
<div><p class="ui mute" style="margin-bottom:14px">Company</p><p class="ui"><a href="/about/">About</a></p><p class="ui"><a href="/mentions-legales/">Legal notice</a></p></div>
<div><p class="ui mute" style="margin-bottom:14px">Elsewhere</p><p class="ui"><a href="https://github.com/Ruwad-io">GitHub</a></p><p class="ui"><a href="mailto:{MAIL}">{MAIL}</a></p></div>
</div>
<hr class="rule" style="margin-top:64px">
<p class="ui mute" style="margin-top:20px;font-size:13px">© 2026 RUWAD SASU · RCS Paris 945 188 605</p>
</div></footer>
</body>
</html>
"""


def inner_hero(current, h1, ar, label, lede, cls=""):
    return f"""<section class="dark hero {cls}">
{header(current)}
<div class="w hero-in" id="main">
<h1 class="d">{h1}</h1>
<div class="tag"><span class="ar" lang="ar">{ar}</span><span class="ui mute" style="font-size:15px">{label}</span></div>
<p class="mute lede">{lede}</p>
</div></section>"""


BAND = '<div class="band" aria-hidden="true"></div>'

IMAGES = json.load(open(os.path.join(ROOT, "content/images.json"), encoding="utf-8")) if os.path.exists(os.path.join(ROOT, "content/images.json")) else {}


def plate(key, cls=""):
    """A photograph of a real historical object, with its credit. Empty if not yet added."""
    im = IMAGES.get(key)
    if not im or not os.path.exists(os.path.join(ROOT, "public", im["src"].lstrip("/"))):
        return ""
    return (f'<figure class="plate {cls}"><img src="{im["src"]}" alt="{im["alt"]}" width="{im["w"]}" height="{im["h"]}" decoding="async">'
            f'<figcaption class="ui">{im["caption"]} <a href="{im["source"]}">{im["credit"]}</a></figcaption></figure>')

# ---------------------------------------------------------------- papers
# Editorial notes live in content/papers.json; titles, pages, dates and PDFs come
# from the paper repositories through scripts/sync_papers.py (content/papers.lock.json).

LINES = json.load(open(os.path.join(ROOT, "content/research-list.json"), encoding="utf-8"))
NOTES = json.load(open(os.path.join(ROOT, "content/papers.json"), encoding="utf-8"))
LOCK = json.load(open(os.path.join(ROOT, "content/papers.lock.json"), encoding="utf-8"))
THEMES = dict(NOTES["themes"], other={"name": "More drafts", "ar": "", "lede": ""})
NOTE_ITEMS = [dict(n, note=True) for n in NOTES.get("notes", [])]
PAPERS = [dict(n, **LOCK[n["slug"]]) for n in NOTES["papers"] if n["slug"] in LOCK]
PAPERS += [dict(slug=k, theme="other", short=v["title"], blurb="", **v)
           for k, v in LOCK.items() if k not in {x["slug"] for x in PAPERS}]
WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split()
COUNT = WORDS[len(PAPERS)] if len(PAPERS) < len(WORDS) else str(len(PAPERS))


def pdf(x):
    return f"/papers/{x['slug']}.pdf"


def cover(x, cls=""):
    """The real first page of the paper, linked to its PDF."""
    return (f'<a class="cover {cls}" href="{pdf(x)}" aria-label="First page of the paper (PDF)">'
            f'<img src="/papers/{x["slug"]}.png" alt="" width="640" height="829" loading="lazy" decoding="async"></a>')


# ---------------------------------------------------------------- pages
def home():
    p = "/"
    principles = "".join(
        f'<div class="pr"><span class="ui accent num">{i}</span><div><h3 class="h3">{t}</h3><p class="mute">{d}</p></div></div>'
        for i, (t, d) in enumerate([
            ("Understand before we build.", "We start on paper. We want to know what can be done, what cannot, and why, before we write a line of code."),
            ("Share what we find.", "Our papers say where each argument stops. Our tools are open source. Others should be able to check our work and build on it."),
            ("Keep people in control.", "Data stays with the people it belongs to. Software that acts for someone asks first."),
            ("Stay with what we build.", "We listen to the people who use it, keep it working, and ask whether it still does good."),
            ("Work at our own scale.", "We admire the scholars of the House of Wisdom for working carefully and sharing what they found. We try to do the same, in a small way.")], 1))
    areas = "".join(
        f'<a class="area" href="{h}"><span class="ar" lang="ar">{ar}</span><span><span class="h3" style="display:block">{n}</span><span class="mute" style="display:block;margin-top:8px">{d}</span></span><span class="ui lk">{l}</span></a>'
        for n, ar, h, d, l in [
            ("Research", "بحث", "/research/", "Theoretical computer science and nearby mathematics: what can be computed, and how much work it takes. Working papers, shared as they evolve.", "Our research"),
            ("Technology", "تقنية", "/technology/", "Open tools that anyone can use and change: assistants that ask before they act, a chat widget for small websites, and smaller utilities.", "Our tools"),
            ("Society", "مجتمع", "/society/", "Projects with people, and advice for organisations that want to change something for the better: families, the diaspora, hospitals, villages.", "Projects and advice")])
    body = f"""<section class="dark hero">
{header(p)}
<div class="w home-hero" id="main">
<div class="hero-grid">
<div>
<h1 class="d">We do the maths, then we build the tool.</h1>
<div class="tag" style="gap:20px;margin-top:36px"><span class="ar" lang="ar" style="font-size:52px">رُوَّاد</span><span class="ui mute" style="font-size:15px">Ruwad, “pioneers”</span></div>
<p class="mute" style="font-size:21px;margin-top:28px;max-width:40ch">Ruwad is a small R&amp;D lab. We work on hard questions, turn what we learn into tools anyone can use, and help people and organisations change things for the better.</p>
<div class="ui cta" style="display:flex;flex-wrap:wrap;gap:20px 28px;align-items:center;margin-top:40px"><a class="btn" href="{WORK}">Work with us</a><a class="lk" href="#how">How we work</a></div>
</div>
{plate("hero", "on-dark")}
</div>
</div></section>
{BAND}
<section class="w sec" id="how">
<div class="row c57">
<div><h2 class="h2">How we work</h2><p style="margin-top:24px;max-width:34ch">The same habits run through everything we do, from a proof to a project in the field.</p></div>
<div class="principles">{principles}<hr class="rule"></div>
</div></section>
<section class="w sec" style="padding-top:0">
<h2 class="h2">What we do</h2>
<div class="areas">{areas}<hr class="rule"></div>
</section>
<section class="w sec" style="padding-top:0">
<div class="split" style="display:flex;justify-content:space-between;align-items:flex-end;gap:32px 48px"><h2 class="h2" style="max-width:17ch">Tell us about a problem you cannot solve yet.</h2><div class="ui" style="display:flex;flex-direction:column;align-items:flex-start;gap:12px"><a class="btn" href="{WORK}">Write to us</a><span class="mute" style="font-size:15px">{MAIL}</span></div></div>
</section>
"""
    return p, head("Ruwad — a small R&amp;D lab: research, open tools and projects with people",
                   "Ruwad is a small R&amp;D lab. We work on hard questions, turn what we learn into open tools, and help people and organisations change things for the better.", p).replace("</head>", LD + "</head>") + body + footer()


def paper_line(x):
    """One entry of the Research list: small figure, published title, then the plain title and the main result. Opens on the summary."""
    s = x["slug"]
    ix = LINES.get(s, {})
    th = f"/papers/thumbs/{s}.jpg"
    thumb = f'<img src="{th}" alt="" width="36" height="36" loading="lazy" decoding="async">' if os.path.exists(os.path.join(ROOT, "public" + th)) else ""
    sk = "<em>Sketch.</em>" if x.get("sketch") else ""
    btn = f'<button id="{s}-btn" type="button">{x["btn"]}</button>' if x.get("btn") else ""
    fig = (f"""<div class="pfig"><div class="fplate{' dark' if x.get('dark') else ''}"><svg class="ill" id="ill-{s}" viewBox="-1.12 -1.12 2.24 2.24" role="img" aria-label="{x['alt']}"></svg><span class="ftag" lang="ar">{x.get('ar', '')}</span></div>
<div class="fcap ui"><span id="{s}-cap">{sk}</span>{btn}</div></div>""" if x.get("alt") else "")
    scale = ""
    if x.get("scale"):
        scale = ('<div class="ui scalebox" aria-label="Smallest eigenvalue: hard below minus 2.085, unknown between minus 2.085 and minus 2.021, easy from about minus 2.021.">'
                 '<div class="scale"><span style="flex:3;background:var(--verm)"></span><span style="flex:1.3;background:repeating-linear-gradient(45deg,var(--line) 0 4px,var(--paper) 4px 8px)"></span><span style="flex:3;background:var(--gold)"></span></div>'
                 '<div class="sl"><span>hard</span><span>−2.085 · open · −2.021</span><span>easy</span></div></div>')
    if x.get("note"):
        meta, links, tech = x["meta"], "", x["blurb"]
    else:
        meta = f'{x["pages"]} pages · Updated <time datetime="{x["iso"]}">{x["updated"]}</time>'
        links = f'<a class="lk" href="{pdf(x)}">Read the paper (PDF)</a>' + (f'<a class="lk" href="https://doi.org/{x["doi"]}">DOI {x["doi"]}</a><a class="lk" href="https://github.com/Ruwad-io/{x["repo"]}">Code and proofs</a>' if x.get("doi") else "")
        tech = f'<strong>{x["title"]}.</strong> {x["blurb"]}'
    if ix.get("computer"):
        meta += " · Computer-assisted proof"
    old = [y for y in PAPERS if LINES.get(y["slug"], {}).get("merged_into") == s]
    merged = ('<p class="ui mute">Replaces ' + " and ".join(
        f'<a id="{y["slug"]}" href="https://doi.org/{y["doi"]}">{y["title"]}</a>' for y in old) + ".</p>") if old else ""
    plain = x.get("plain_title", "")
    if x["title"].startswith(plain):  # the published title already says it
        plain = ""
    subj = x.get("subject") or x.get("short", s).split("<")[0].strip().replace(" ", "%20")
    return f"""<details class="pl" id="{s}"{' data-computer' if ix.get('computer') else ''}><summary><span class="th">{thumb}</span><span class="pt">{x['title']}</span><span class="ex ui">{plain}</span><span class="res ui">{ix.get('result', '')}</span></summary>
<div class="pin{'' if fig else ' nofig'}">{fig}<div class="ptx"><p>{x.get('plain', x.get('blurb', ''))}</p>{scale}<p class="why">Why it matters: {x.get('why', '')}</p>
<details class="tech"><summary class="ui">Technical abstract</summary><p>{tech}</p></details>{merged}
<p class="ui mute">{meta}</p>
<p class="ui links">{links}<a class="lk mute" href="mailto:{MAIL}?subject={subj}">Write to us about it</a></p></div></div></details>"""


def research():
    p = "/research/"
    groups = [(t, th, [x for x in PAPERS + NOTE_ITEMS if x["theme"] == t and "merged_into" not in LINES.get(x["slug"], {})])
              for t, th in THEMES.items()]
    groups = [g for g in groups if g[2]]
    total = sum(len(g[2]) for g in groups)
    # Fill the left column until it holds about half of the lines.
    size, left = [len(g[2]) + 1 for g in groups], 0
    while left < len(groups) - 1 and sum(size[:left]) + size[left] / 2 < sum(size) / 2:
        left += 1
    secs = [f'<section class="cat" id="{t}"><h2 class="h3">{th["name"]}<span class="ui mute">{len(xs)}</span></h2>' + "".join(map(paper_line, xs)) + "</section>"
            for t, th, xs in groups]
    chips = f'<button type="button" data-t="" aria-pressed="true">All<i>{total}</i></button>' + "".join(
        f'<button type="button" data-t="{t}" aria-pressed="false">{th.get("chip", th["name"])}<i>{len(xs)}</i></button>' for t, th, xs in groups)
    ca = sum(bool(LINES.get(x["slug"], {}).get("computer")) for g in groups for x in g[2])
    chips += f'<button type="button" data-t="computer" aria-pressed="false">Computer-assisted<i>{ca}</i></button>'
    arts = f"""<div class="lbar ui" id="lbar" hidden><div class="w"><input id="q" type="search" placeholder="Search" aria-label="Search the papers"><div class="chips" id="chips" role="group" aria-label="Filter the papers">{chips}</div><span class="vh" id="count" role="status">{total} papers</span></div></div>
<div class="w plist" id="plist"><div>{"".join(secs[:left])}</div><div>{"".join(secs[left:])}</div><p id="none" hidden>No paper matches. <button type="button" class="ui" id="reset">Clear the filters</button></p></div>"""
    body = inner_hero(p, "What can be computed, and how much work it takes.", "بحث", "Research",
                      "Published papers by Sameh Mohamed, each with a DOI and its code, shared before peer review. Some were written with the help of AI systems, and their first page says so.", "short")
    body += f"""{BAND}{arts}<section class="w line" style="padding-bottom:96px"><div class="row c57" style="padding:96px 0 24px">
<h2 class="h2" style="font-size:44px">What we work on</h2>
<div class="prose"><p>Most of our questions are simple to state: how much work does a problem really need? We look for lower bounds, proofs that no circuit or algorithm of a certain kind can do better, and for hard cases where solvers get stuck. Sometimes the same tools reach a question from graphs, spin systems or dynamical systems, and we follow it.</p>
<p>This work comes before the tools. Knowing where a problem is hard tells us where to stop looking for a shortcut, and where an approximate answer, or a person in the loop, is the honest design.</p>
<p class="mute">The proofs are written in full, and each paper states what it leaves open. None has been reviewed by a referee yet. Some were written with the help of AI systems, and their first page says so. Each link opens the latest version.</p></div></div></section>{BAND}<script src="/research-figures.js" defer></script><script src="/research-list.js" defer></script>"""
    return p, head("Research — Ruwad", "Working papers in theoretical computer science and mathematics: lower bounds for circuits, hard cases for satisfiability, graphs and dynamical systems. Each PDF is the latest version.", p) + body + footer()


def technology():
    p = "/technology/"

    def row(name, desc, lang, links, cmd="", small=False):
        lk = "".join(f'<p style="margin-top:10px"><a class="lk" href="{h}"{f" aria-label={chr(34)}{a}{chr(34)}" if a else ""}>{t}</a></p>' for t, h, a in links)
        c = f'<p style="margin-top:16px"><code class="code">{cmd}</code></p>' if cmd else ""
        return f"""<article class="row tool-row{" small" if small else ""}">
<div class="tname">{icon("technology", 14, "#B4472E")}<h2 class="h2" style="font-size:{32 if small else 40}px">{name}</h2></div>
<div><p style="font-size:20px">{desc}</p>{c}</div>
<div class="ui r"><p class="mute">{lang}</p>{lk}</div></article>"""
    body = inner_hero(p, "Open tools, free to use and to change.", "تقنية", "Technology",
                      "Software we publish on GitHub, all under the MIT licence.")
    body += BAND + '<section class="w" style="padding-top:48px;padding-bottom:112px">'
    body += row("askmywa", "Lets an AI assistant read and search your WhatsApp, from an archive kept on your own machine. Every message it writes waits for your approval.", "Go · MIT",
                [("askmywa.com", "https://askmywa.com", ""), ("View on GitHub", "https://github.com/Ruwad-io/askmywa", "askmywa on GitHub")], "brew install ruwad-io/tap/askmywa")
    body += row("PocketPing", "A chat widget for your website. Visitors write; you answer from Telegram, Discord or Slack. An AI replies when you are away.", "TypeScript · MIT",
                [("pocketping.io", "https://pocketping.io", ""), ("View on GitHub", "https://github.com/Ruwad-io/pocketping", "PocketPing on GitHub")], "npm install @pocketping/widget")
    body += '<div id="smaller-tools" class="line" style="padding:64px 0 20px"><h2 class="h3" style="font-size:30px">Smaller tools</h2><p class="mute" style="margin-top:10px;max-width:52ch">Utilities we wrote because we needed them, and share in case they help others.</p></div>'
    body += row("Slack offboarding", "A script for offboarding people from a Slack workspace.", "Python · MIT",
                [("View on GitHub", "https://github.com/Ruwad-io/slack-offboarding", "Slack offboarding on GitHub")], small=True)
    body += row("Freebox Player web app", "Runs a web page full screen on a Freebox Player, like an app, and launches it remotely.", "Python · MIT",
                [("View on GitHub", "https://github.com/Ruwad-io/freebox-player-webapp", "Freebox Player web app on GitHub")], small=True)
    body += '<hr class="rule"></section>'
    return p, head("Technology — Ruwad", "Open tools from Ruwad, all under the MIT licence: askmywa, PocketPing and smaller utilities.", p) + body + footer()


def society():
    p = "/society/"
    advice = "".join(
        f'<div class="pr"><span class="ui accent num">{i}</span><div><h3 class="h3">{t}</h3><p class="mute">{d}</p></div></div>'
        for i, (t, d) in enumerate([
            ("R&amp;D sprints", "A question you cannot answer yet. We prototype, measure, and tell you plainly what works and what does not, in a few weeks."),
            ("AI that asks first", "Assistants and agents that keep your data on your side and ask before they act, built with the care we put into our own tools."),
            ("Caregivers who build", 'Hospitals where caregivers build their own small apps, safely. Our <a class="lk" href="/white-paper/">white paper with Thomas Gharmoul</a> sets out the organisation and the starter kit.')], 1))
    projects = "".join(
        f'<div class="proj"><div><h3 class="h3">{n}</h3><p class="ui meta">{icon(ic, 14, "#B4472E")}{st}</p></div><p class="mute">{d}</p><p class="ui">{l}</p></div>'
        for n, ic, st, d, l in [
            ("Berkat", "society", "Live", "Peer-to-peer delivery for the diaspora. Travellers from your own circles carry the parcel, and payment waits in escrow until the handoff.", '<a class="lk" href="https://www.berkat.io">berkat.io</a>'),
            ("Jalsa", "society", "Early build", "Games for the living room: the TV is the screen, and the phones in the room are the controllers. A way to bring a family together around one screen.", ""),
            ("Drones for villages", "plan", "In preparation", "Improving daily life in villages with drones.", "")])
    body = inner_hero(p, "Changing things for the better, with the people concerned.", "مجتمع", "Society",
                      "Technology is only useful when it reaches someone. We advise organisations that want to change how they work, and we run a few projects of our own.")
    body += f"""{BAND}<section class="w sec">
<div class="row c57">
<div><h2 class="h2">Advice</h2><p style="margin-top:24px;max-width:34ch">For teams that want to change something and are not sure where to start. We begin by listening, then we build the smallest thing that can show whether the idea holds.</p>
<p class="ui" style="margin-top:28px"><a class="btn ink" href="{WORK}">Talk to us</a></p></div>
<div class="principles">{advice}<hr class="rule"></div>
</div></section>
<section class="w sec" style="padding-top:0">
<div class="row c57">
<div><h2 class="h2">Projects</h2><p style="margin-top:24px;max-width:34ch">Things we started because they seemed worth doing. Some are live, some are still taking shape.</p></div>
<div class="projects">{projects}<hr class="rule"></div>
</div></section>"""
    return p, head("Society — Ruwad", "Advice for organisations that want to change things for the better, and projects with people: Berkat, Jalsa and drones for villages.", p) + body + footer()


def white_paper():
    p = "/white-paper/"
    kv = "".join(f'<div><span class="ui mute">{k}</span><span>{v}</span></div>' for k, v in [
        ("Authors", "Thomas Gharmoul and Sameh Mohamed"),
        ("Subject", "The organisation a hospital needs for vibe coding, and the minimal package to start"),
        ("Proposal", "A CLAS: a local centre for health applications"),
        ("Preface", "Patrick Mazaud, French National Order of Pharmacists"),
        ("Language", "French"),
        ("Licence", "CC BY 4.0: free to share and adapt, with credit")])
    body = inner_hero(p, "Vibe coding in healthcare", "ورقة بيضاء", "White paper",
                      "A white paper by Thomas Gharmoul and Sameh Mohamed, published under the CC BY 4.0 licence. Written in French.")
    body += f"""{BAND}<section class="w sec" style="padding-top:112px">
<div class="row c75">
<div>
<p style="font-size:26px;line-height:1.5;font-style:italic;max-width:30ch">Caregivers can now build small apps by describing them to an AI. The white paper asks what a hospital needs to let them do it well.</p>
<p style="margin-top:32px;max-width:56ch">It sets out the organisation a health establishment needs, and the minimal package to start vibe coding apps. At its centre is a proposal: the CLAS, a local centre for health applications inside each hospital.</p>
<div class="ui" style="display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;margin-top:40px"><a class="btn ink" href="mailto:{MAIL}?subject=White%20paper%20copy">Ask for a copy (PDF)</a><span class="mute">{MAIL}</span></div>
</div>
<div class="kv">{kv}<hr class="rule"></div>
</div></section>"""
    return p, head("White paper: Vibe coding in healthcare — Ruwad", "A white paper by Thomas Gharmoul and Sameh Mohamed on how a hospital can let caregivers build their own apps, and the minimal package to start. CC BY 4.0.", p) + body + footer()


def about():
    p = "/about/"
    kv = "".join(f'<div><span class="ui mute">{k}</span><span>{v}</span></div>' for k, v in [
        ("Company", "RUWAD SASU"), ("Founded", "2023"), ("Registration", "RCS Paris 945 188 605"), ("Capital", "10 €"),
        ("Contact", f'<a class="lk" style="font-size:inherit" href="mailto:{MAIL}">{MAIL}</a>'),
        ("Code", '<a class="lk" style="font-size:inherit" href="https://github.com/Ruwad-io">github.com/Ruwad-io</a>')])
    body = inner_hero(p, "A name to live up to.", "من نحن", "About",
                      "Ruwad means pioneers. We take the name as a debt, not a title. A small R&amp;D lab, founded in 2023: rigorous about proofs, practical about tools, and careful about the people they serve.")
    body += f"""{BAND}<section class="w" style="padding-top:112px">
<div class="row c57">
<h2 class="h2" style="font-size:44px">Where the words come from</h2>
<div><p style="font-size:23px;line-height:1.55">Around 820, al-Khwārizmī worked at the House of Wisdom in Baghdad. Algebra takes its name from his book, <i>Al-Jabr</i>. The word algorithm comes from his name.</p>
<p class="mute" style="margin-top:20px">Our research is about algorithms, so we use his words every day. We are not his heirs, only grateful readers. We try to add one small stone, carefully, and to say where it is still fragile.</p></div>
</div></section>
<section class="w sec" style="padding-top:112px"><div class="row c57">
<h2 class="h2" style="font-size:44px">The company</h2><div class="kv">{kv}<hr class="rule"></div></div></section>"""
    return p, head("About — Ruwad", "Ruwad means pioneers. A small R&amp;D lab founded in 2023: rigorous about proofs, practical about tools, and careful about the people they serve.", p) + body + footer()


LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Ruwad","legalName":"RUWAD SASU","alternateName":"رُوَّاد","url":"https://ruwad.io","logo":"https://ruwad.io/logo.jpg","foundingDate":"2023","email":"contact@ruwad.io","sameAs":["https://github.com/Ruwad-io"]}</script>
"""


if __name__ == "__main__":
    pages = [home(), research(), technology(), society(), white_paper(), about()]
    for path, html in pages:
        out = os.path.join(ROOT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", out, len(html))
    # What is live, so the scheduled sync can tell whether a draft changed.
    os.makedirs(os.path.join(ROOT, "public/papers"), exist_ok=True)
    with open(os.path.join(ROOT, "public/papers/lock.json"), "w", encoding="utf-8") as fh:
        json.dump(LOCK, fh, indent=1, ensure_ascii=False)
