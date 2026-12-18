"""Generate the static pages of ruwad.io.

Run:  python3 scripts/build.py   (then `npm run build` bundles them with Vite)
Each page is written to <slug>/index.html, so URLs stay clean: /research/, /about/ ...
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from astrolabe import astrolabe  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ruwad.io"
MAIL = "contact@ruwad.io"
WORK = f"mailto:{MAIL}?subject=Working%20with%20Ruwad"

NAV = [("Research", "/research/"), ("Technology", "/technology/"), ("Society", "/society/"),
       ("White paper", "/white-paper/"), ("About", "/about/")]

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


def sky(cx, cy, re, rot, w=1440, h=780, op=.7, labels=False, uid="h", label=None):
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    cap = ('<text class="star cap" x="640" y="784">An astrolabe, computed and drawn in code.</text>'
           '<text class="star cap" x="640" y="802">Its stars still carry their Arabic names.</text>') if labels else ''
    return (f'<svg class="sky" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {aria}>'
            + astrolabe(cx, cy, re, rot, op, labels=labels, uid=uid) + cap + '</svg>')


FOOTER_SVG = ('<svg width="1440" height="420" viewBox="0 0 1440 420" aria-hidden="true">'
              + astrolabe(1230, 250, 215, None, .42, animate=False, uid="f") + '</svg>')


def footer():
    work = "".join(f'<p class="ui"><a href="{h}">{n}</a></p>' for n, h in NAV[:4])
    return f"""<footer class="dark">
{FOOTER_SVG}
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


def inner_hero(current, svg, h1, ar, label, lede):
    return f"""<section class="dark hero still">
{svg}
{header(current)}
<div class="w hero-in" id="main">
<h1 class="d">{h1}</h1>
<div class="tag"><span class="ar" lang="ar">{ar}</span><span class="ui mute" style="font-size:15px">{label}</span></div>
<p class="mute lede">{lede}</p>
</div></section>"""


BAND = '<div class="band" aria-hidden="true"></div>'

# ---------------------------------------------------------------- papers
# Editorial notes live in content/papers.json; titles, pages, dates and PDFs come
# from the paper repositories through scripts/sync_papers.py (content/papers.lock.json).
import json  # noqa: E402

NOTES = json.load(open(os.path.join(ROOT, "content/papers.json"), encoding="utf-8"))
LOCK = json.load(open(os.path.join(ROOT, "content/papers.lock.json"), encoding="utf-8"))
THEMES = dict(NOTES["themes"], other="More drafts")
PAPERS = [dict(n, **LOCK[n["slug"]]) for n in NOTES["papers"] if n["slug"] in LOCK]
PAPERS += [dict(slug=k, theme="other", short=v["title"], blurb="", **v)
           for k, v in LOCK.items() if k not in {x["slug"] for x in PAPERS}]
WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split()
COUNT = WORDS[len(PAPERS)] if len(PAPERS) < len(WORDS) else str(len(PAPERS))


def pdf(x):
    return f"/papers/{x['slug']}.pdf"


def cover(x, cls=""):
    """The real first page of the latest draft, linked to its PDF."""
    return (f'<a class="cover {cls}" href="{pdf(x)}" aria-label="First page of the draft (PDF)">'
            f'<img src="/papers/{x["slug"]}.png" alt="" width="640" height="829" loading="lazy" decoding="async"></a>')


# ---------------------------------------------------------------- pages
def home():
    p = "/"
    svg = sky(1090, 452, 225, 190, h=900, op=1, labels=True, uid="h",
              label="An astrolabe. Its rete points to bright stars whose names come from Arabic: Vega, Altair, Deneb, Aldebaran, Rigel and others.")
    quick = "".join(
        f'<a href="{h}">{icon(i, 16)}<b>{n}</b><span class="mute" style="font-size:14px">{s}</span></a>'
        for n, h, i, s in [("Research", "/research/", "research", f"{len(PAPERS)} papers"),
                           ("Technology", "/technology/", "technology", "4 open tools"),
                           ("Society", "/society/", "society", "3 projects"),
                           ("White paper", "/white-paper/", "paper", "Vibe coding in healthcare")])
    phases = "".join(
        f'<div class="phase"><span class="h3" style="font-size:24px;font-style:italic">{n}</span><span style="font-size:17px;line-height:1.55">{t}</span></div>'
        for n, t in [("Research", "We start on paper: what can be done, what cannot, and why."),
                     ("Technology", "We turn it into open tools that anyone can use and change."),
                     ("Society", "We take them into the field: hospitals, families, the diaspora, villages."),
                     ("Care", "We stay with what we build. We listen to the people who use it, keep it working, and ask whether it still does good.")])
    feat = [next(x for x in PAPERS if x["theme"] == t) for t in NOTES["themes"] if any(x["theme"] == t for x in PAPERS)]
    papers = "".join(
        f'<a class="paper-l" href="/research/#{x["slug"]}">{icon("research", 14, "#B4472E")}'
        f'<span><span class="h3" style="display:block;font-size:21px">{x["short"]}</span><span class="mute" style="display:block;font-size:16px;line-height:1.5;margin-top:4px">{x["blurb"]}</span></span>'
        f'<span class="ui mute">{x["pages"]} pp</span></a>' for x in feat)
    tools = "".join(
        f'<a class="tool" href="{h}"><span><span class="h3" style="display:block;font-size:24px">{n}</span><span class="mute" style="display:block;font-size:17px;margin-top:6px;max-width:52ch">{d}</span>{c}</span><span class="ui mute r" style="padding-top:6px">{l}</span></a>'
        for n, h, d, c, l in [
            ("askmywa", "https://askmywa.com", "Lets an AI assistant read and search your WhatsApp, from an archive kept on your own machine. Every message it writes waits for your approval.", '<span style="display:block;margin-top:12px"><code class="code">brew install ruwad-io/tap/askmywa</code></span>', "Go · MIT"),
            ("PocketPing", "https://pocketping.io", "A chat widget for your website. Visitors write; you answer from Telegram, Discord or Slack. An AI replies when you are away.", '<span style="display:block;margin-top:12px"><code class="code">npm install @pocketping/widget</code></span>', "TypeScript · MIT"),
            ("Smaller tools", "/technology/#smaller-tools", "Utilities we wrote because we needed them, and share in case they help others: a Slack offboarding script, and a tool that runs a web page full screen on a Freebox Player.", "", "Python · MIT")])
    offers = "".join(
        f'<div class="row c48 offer"><h3 class="h3" style="font-size:28px">{n}</h3><p class="mute" style="font-size:18px;line-height:1.6;max-width:56ch">{t}</p></div>'
        for n, t in [("R&amp;D sprints", "A question you cannot answer yet. We prototype, measure, and tell you plainly what works and what does not, in a few weeks."),
                     ("AI that asks first", "Assistants and agents that keep your data on your side and ask before they act: the care we put into askmywa and PocketPing."),
                     ("Caregivers who build", "For hospitals: the organisation and starter kit from our white paper, so caregivers can build their own apps safely.")])
    body = f"""<section class="dark hero">
{svg}
{header(p)}
<div class="w home-hero" id="main">
<h1 class="d">We do the maths, then we build the tool.</h1>
<div class="tag" style="gap:20px;margin-top:36px"><span class="ar" lang="ar" style="font-size:52px">رُوَّاد</span><span class="ui mute" style="font-size:15px">Ruwad, “pioneers”</span></div>
<p class="mute" style="font-size:21px;margin-top:28px;max-width:40ch">Ruwad is an R&amp;D lab. We prove what is possible, turn it into open tools, and take them to people who need them: hospitals, families, the diaspora. We admire the scholars of the House of Wisdom for working carefully and sharing what they found. We try to do the same, at our own small scale.</p>
<div class="ui cta" style="display:flex;flex-wrap:wrap;gap:20px 28px;align-items:center;margin-top:40px"><a class="btn" href="{WORK}">Work with us</a><a class="lk" href="/technology/">See what we build</a></div>
<nav class="ui quick" aria-label="Our work">{quick}</nav>
</div></section>
{BAND}
<section class="w sec" style="padding-bottom:112px">
<div class="row c66 mid">
<div><h2 class="h2">One cycle, four phases.</h2><p style="margin-top:24px;max-width:40ch">Like the moon in al-Bīrūnī’s diagrams, our work goes round. Each phase lights the next.</p><div class="list" style="margin-top:36px">{phases}</div><hr class="rule"></div>
<figure>{MOON}<figcaption class="ui mute" style="margin-top:14px;text-align:center">In the manner of the lunar-phase drawings in al-Bīrūnī’s <i>Book of Instruction</i>, 1029.</figcaption></figure>
</div></section>
<section class="w sec">
<div class="row c75">
<figure>{cover(PAPERS[0])}<figcaption class="ui mute" style="margin-top:16px">First page of “{PAPERS[0]["short"]}”, latest draft, {PAPERS[0]["pages"]} pages.</figcaption></figure>
<div>
<h2 class="h2">{COUNT.capitalize()} papers on what can be computed, and how fast.</h2>
<p style="margin-top:24px;max-width:40ch">Lower bounds for circuits, hard cases for satisfiability, and a few questions from graphs and dynamical systems. Each paper states what it proves and what it leaves open. They are working drafts, shared before peer review.</p>
<div class="list" style="margin-top:40px">{papers}</div>
<p class="ui" style="margin-top:28px"><a class="lk" href="/research/">See all {COUNT} papers</a></p>
</div></div></section>
<section class="dark" style="overflow:hidden">
<div class="w sec">
<div class="row c57 mid" style="gap:72px">
<div>
<h2 class="h2">Berkat. Send it with someone already on the way.</h2>
<div class="ui mute" style="display:flex;align-items:center;gap:12px;margin-top:20px">{icon("society")}<span>A Ruwad project, live at berkat.io</span></div>
<p class="mute" style="margin-top:24px;max-width:38ch">Peer-to-peer delivery for the diaspora. Travellers from your own circles carry the parcel, and payment waits in escrow until the handoff.</p>
<div class="ui" style="display:flex;flex-wrap:wrap;gap:20px 28px;align-items:center;margin-top:36px"><a class="btn" href="https://www.berkat.io">Open berkat.io</a><a class="lk" href="/society/">Jalsa, drones and the rest</a></div>
</div>
<figure>{ROUTE}</figure>
</div></div></section>
<section class="w sec">
<div class="row c57">
<div><h2 class="h2">Open tools, free to use and to change.</h2>
<p style="margin-top:24px;max-width:36ch">Software we publish on GitHub, all under the MIT licence.</p>
<p class="ui" style="margin-top:28px"><a class="lk" href="https://github.com/Ruwad-io">See them on GitHub</a></p></div>
<div><div class="list">{tools}</div><hr class="rule"></div>
</div></section>
<section class="wine">
<div class="w sec">
<h2 class="d xl">Vibe coding in healthcare</h2>
<div class="ui" style="display:flex;align-items:center;gap:12px;margin-top:24px;color:rgba(243,244,241,.78)">{icon("paper")}<span>White paper by Thomas Gharmoul and Sameh Mohamed · CC BY 4.0</span></div>
<p style="color:rgba(243,244,241,.85);font-size:23px;line-height:1.55;margin-top:40px;max-width:52ch">How a hospital can organise itself so that caregivers build their own apps, and the minimal package they need to start.</p>
<div class="ui" style="margin-top:36px"><a class="btn" href="/white-paper/">Read about the white paper</a></div>
</div></section>
<section class="w sec">
<div class="split" style="display:flex;justify-content:space-between;align-items:flex-end;gap:32px 48px"><h2 class="h2" style="max-width:17ch">Tell us about a problem you cannot solve yet.</h2><div class="ui" style="display:flex;flex-direction:column;align-items:flex-start;gap:12px"><a class="btn" href="{WORK}">Write to us</a><span class="mute" style="font-size:15px">{MAIL}</span></div></div>
<div style="margin-top:56px">{offers}<hr class="rule"></div>
</section>
"""
    return p, head("Ruwad — R&amp;D lab: research, open tools and projects with people",
                   "Ruwad is a small R&amp;D lab. We prove what is possible, turn it into open tools, and take them to people who need them: hospitals, families, the diaspora.", p).replace("</head>", LD + "</head>") + body + footer()


def research():
    p = "/research/"
    arts = ""
    for t, name in THEMES.items():
        xs = [x for x in PAPERS if x["theme"] == t]
        if not xs:
            continue
        arts += f'<h2 class="h3 theme" id="{t}">{name}</h2><div class="pp-grid">'
        for x in xs:
            blurb = f'<p class="blurb">{x["blurb"]}</p>' if x["blurb"] else ""
            arts += f"""<article class="pp" id="{x["slug"]}">
{cover(x)}
<div>
<h3 class="h3 pt"><a href="{pdf(x)}">{x["title"]}</a></h3>
{blurb}<p class="ui meta">{icon("research", 14, "#B4472E")}<span>{x["pages"]} pages · Updated <time datetime="{x["iso"]}">{x["updated"]}</time></span></p>
<p class="ui links"><a class="lk" href="{pdf(x)}">Read the latest draft (PDF)</a><a class="lk mute" href="mailto:{MAIL}?subject={x["short"].split("<")[0].strip().replace(" ", "%20")}%20(draft)">Write to us about it</a></p>
</div></article>"""
        arts += "</div>"
    body = inner_hero(p, sky(1150, 480, 230, -70, uid="h"), "What can be computed, and how fast.", "بحث", "Research",
                      f"{COUNT.capitalize()} working drafts by Sameh Mohamed: lower bounds for circuits, hard cases for satisfiability, and questions from graphs and dynamical systems. Not yet refereed.")
    body += f"""<section class="w" style="padding-bottom:96px"><div class="row c66" style="gap:80px;padding:72px 0 24px">
<h2 class="h2" style="font-size:44px">{COUNT.capitalize()} drafts, shared as they evolve.</h2>
<p class="mute">The proofs are written in full, and each paper states what it leaves open. None has been reviewed by a referee yet, and some were written with the help of AI systems, as their first page says. Each link opens the latest version of the draft.</p></div>{arts}</section>{BAND}"""
    return p, head("Research — Ruwad", f"{COUNT.capitalize()} working drafts: lower bounds for circuits, hard cases for satisfiability, graphs and dynamical systems. Each PDF is the latest version.", p) + body + footer()


def technology():
    p = "/technology/"

    def row(name, desc, lang, links, cmd="", small=False):
        lk = "".join(f'<p style="margin-top:10px"><a class="lk" href="{h}"{f" aria-label={chr(34)}{a}{chr(34)}" if a else ""}>{t}</a></p>' for t, h, a in links)
        c = f'<p style="margin-top:16px"><code class="code">{cmd}</code></p>' if cmd else ""
        return f"""<article class="row tool-row{" small" if small else ""}">
<div class="tname">{icon("technology", 14, "#B4472E")}<h2 class="h2" style="font-size:{32 if small else 40}px">{name}</h2></div>
<div><p style="font-size:20px">{desc}</p>{c}</div>
<div class="ui r"><p class="mute">{lang}</p>{lk}</div></article>"""
    body = inner_hero(p, sky(1260, 600, 250, -140, uid="h"), "Open tools, free to use and to change.", "تقنية", "Technology",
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
    body = inner_hero(p, sky(1120, 470, 210, 150, uid="h"), "Projects with people, here and abroad.", "مجتمع", "Society",
                      "Technology is only useful when it reaches someone. These projects take it to families, to the diaspora, and to villages.")
    body += f"""{BAND}<section class="w sec" style="padding-top:112px;padding-bottom:112px">
<div class="row c57 mid" style="gap:72px">
<div><h2 class="h2">Berkat</h2>
<p class="ui meta">{icon("society", 14, "#B4472E")}Live · berkat.io</p>
<p class="claim">Send it with someone already on the way.</p>
<p class="mute" style="margin-top:18px">Peer-to-peer delivery for the diaspora. Travellers from your own circles carry the parcel. Payment waits in escrow until the handoff. On the web, iOS and Android, in six languages.</p>
<p class="ui" style="margin-top:28px"><a class="btn ink" href="https://www.berkat.io">Open berkat.io</a></p></div>
<figure class="dark" style="border-radius:10px;padding:8px">{ROUTE}</figure>
</div></section>
<section class="dark"><div class="w sec pair" style="padding-top:112px;padding-bottom:112px">
<div><h2 class="h2" style="font-size:48px">Jalsa</h2><p class="ui mute" style="display:flex;gap:10px;align-items:center;margin-top:14px">{icon("society")}Early build</p>
<p class="mute" style="margin-top:20px;max-width:36ch">Games for the living room: the TV is the screen, and the phones in the room are the controllers. A way to bring a family together around one screen.</p></div>
<div><h2 class="h2" style="font-size:48px">Drones for villages</h2><p class="ui mute" style="display:flex;gap:10px;align-items:center;margin-top:14px">{icon("plan")}In preparation</p>
<p class="mute" style="margin-top:20px;max-width:36ch">A project to improve daily life in villages with drones.</p></div>
</div></section>"""
    return p, head("Society — Ruwad", "Projects that take technology to people: Berkat, peer-to-peer delivery for the diaspora; Jalsa, games for the living room; drones for villages.", p) + body + footer()


def white_paper():
    p = "/white-paper/"
    kv = "".join(f'<div><span class="ui mute">{k}</span><span>{v}</span></div>' for k, v in [
        ("Authors", "Thomas Gharmoul and Sameh Mohamed"),
        ("Subject", "The organisation a hospital needs for vibe coding, and the minimal package to start"),
        ("Proposal", "A CLAS: a local centre for health applications"),
        ("Preface", "Patrick Mazaud, French National Order of Pharmacists"),
        ("Language", "French"),
        ("Licence", "CC BY 4.0: free to share and adapt, with credit")])
    body = inner_hero(p, sky(1180, 420, 190, 50, uid="h"), "Vibe coding in healthcare", "ورقة بيضاء", "White paper",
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
    body = inner_hero(p, sky(1120, 400, 175, -110, uid="h"), "A name to live up to.", "من نحن", "About",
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


# ---------------------------------------------------------------- drawings
def moon_diagram():
    import math
    s = ['<svg width="560" height="560" viewBox="0 0 560 560" role="img" aria-label="A diagram in the style of al-Bīrūnī’s lunar phases: four phases of our work around one centre: Research, Technology, Society and Care." style="display:block;max-width:100%;height:auto;margin:0 auto">',
         '<g fill="none" stroke="#221B14"><circle cx="280" cy="280" r="262" stroke-width="1.4"/><circle cx="280" cy="280" r="254" stroke-width=".6"/>']
    d = []
    for i in range(72):
        t = math.radians(i * 5)
        ln = 14 if i % 2 == 0 else 8
        d.append(f"M{280 + 254 * math.cos(t):.1f} {280 + 254 * math.sin(t):.1f}L{280 + (254 - ln) * math.cos(t):.1f} {280 + (254 - ln) * math.sin(t):.1f}")
    s.append(f'<path d="{"".join(d)}" stroke-width=".7" opacity=".7"/>')
    s.append('<circle cx="280" cy="280" r="190" stroke="#B4472E" stroke-dasharray="3 5"/></g>')
    t = 'style="font-family:Fraunces,Georgia,serif;font-style:italic;font-size:22px;fill:#221B14"'
    # Research: full (light) moon on top; Technology: half lit on the right; Society: new moon; Care: half lit on the left
    for (x, y, lx, ly, name, kind) in [(280, 90, 280, 52, "Research", "full"), (470, 280, 470, 334, "Technology", "left"),
                                       (280, 470, 280, 522, "Society", "new"), (90, 280, 90, 334, "Care", "right")]:
        s.append(f'<line x1="280" y1="280" x2="{280 + (x - 280) * 166 / 190:.1f}" y2="{280 + (y - 280) * 166 / 190:.1f}" stroke="#B4472E" stroke-width="1.1"/>')
        fill = "#FBF4E6" if kind == "full" else "#13203F"
        s.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{fill}" stroke="#221B14" stroke-width="1.2"/>')
        if kind == "right":
            s.append(f'<path d="M{x} {y - 24}A24 24 0 0 1 {x} {y + 24}Z" fill="#FBF4E6" stroke="#221B14" stroke-width=".6"/>')
        if kind == "left":
            s.append(f'<path d="M{x} {y - 24}A24 24 0 0 0 {x} {y + 24}Z" fill="#FBF4E6" stroke="#221B14" stroke-width=".6"/>')
        s.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" {t}>{name}</text>')
    pts = []
    for i in range(16):
        r = 34 if i % 2 == 0 else 17.3
        a = math.radians(i * 22.5 - 90)
        pts.append(f"{280 + r * math.cos(a):.1f},{280 + r * math.sin(a):.1f}")
    s.append(f'<polygon points="{" ".join(pts)}" fill="#C8963E" stroke="#221B14"/><circle cx="280" cy="280" r="12" fill="#B4472E" stroke="#221B14"/></svg>')
    return "".join(s)


def route():
    """Two dots joined by a traveller's arc: a parcel carried by someone already on the way."""
    return ('<svg class="route" viewBox="0 0 640 400" role="img" aria-label="A parcel travelling from one home to another along a traveller\'s route.">'
            '<rect width="640" height="400" rx="10" fill="#13203F"/>'
            '<g fill="none" stroke="#C8963E" opacity=".28">'
            + "".join(f'<circle cx="320" cy="560" r="{r}"/>' for r in (220, 300, 380, 460))
            + '</g>'
            '<path d="M110 290 C 210 70, 430 70, 530 290" fill="none" stroke="#D5A43A" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
            '<circle cx="110" cy="290" r="9" fill="#B4472E" stroke="#F4ECDC" stroke-width="2"/>'
            '<circle cx="530" cy="290" r="9" fill="#B4472E" stroke="#F4ECDC" stroke-width="2"/>'
            '<g transform="translate(305 113)"><rect width="30" height="26" rx="3" fill="#F4ECDC"/><path d="M0 9H30M15 0V26" stroke="#B4472E" stroke-width="2"/></g>'
            '<g font-family="Archivo,system-ui,sans-serif" font-size="15" fill="rgba(244,236,220,.78)" text-anchor="middle">'
            '<text x="110" y="326">Sender</text><text x="530" y="326">Family</text><text x="320" y="92">A traveller from your circle</text></g>'
            '<text x="320" y="370" text-anchor="middle" font-family="Archivo,system-ui,sans-serif" font-size="13" fill="rgba(244,236,220,.55)">Payment held in escrow until the handoff</text>'
            '</svg>')


LD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Ruwad","legalName":"RUWAD SASU","alternateName":"رُوَّاد","url":"https://ruwad.io","logo":"https://ruwad.io/logo.jpg","foundingDate":"2023","email":"contact@ruwad.io","sameAs":["https://github.com/Ruwad-io"]}</script>
"""
MOON = moon_diagram()
ROUTE = route()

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
