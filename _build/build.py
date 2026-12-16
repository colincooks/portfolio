"""Builds the static site from data.py. Run from the repo root: python3 _build/build.py"""
import html, os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from data import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
CATNAME = {c[0]: c[1] for c in CATEGORIES}


FLAT = ("graph-", "pred-", "drawing", "annotated", "routing", "cim-", "layout", "cad", "cam", "corell", "screenshot", "page-", "manual", "layout", "make", "photo.jpg", "handscrubber", "page-0001")


from PIL import Image, ImageOps


def thumb(rel, pre, size=720):
    """rel is a repo path like assets/img/x/y.jpg; returns URL of a smaller copy (created on demand)."""
    src = os.path.join(ROOT, rel)
    dst_rel = rel.replace("assets/", "assets/thumb/", 1)
    dst = os.path.join(ROOT, dst_rel)
    if os.path.exists(src) and (not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src)):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        im.thumbnail((size, size))
        im.save(dst, quality=78, optimize=True, progressive=True)
    return pre + (dst_rel if os.path.exists(dst) else rel)


def img_tile(m, pre):
    cap = ""
    if isinstance(m, str):
        u = f"{pre}assets/img/{m}"
    elif m[0] == "img":
        u, cap = f"{pre}assets/img/{m[1]}", m[2]
    else:
        u = WIX.format(m[1])
    fit = " fit" if any(k in u.lower() for k in FLAT) else ""
    t = thumb(u[len(pre):], pre) if u.startswith(pre + "assets/") else u
    if cap:
        return (f'<figure class="cap"><a class="tile{fit}" href="{u}" data-lb data-cap="{e(cap)}"><img src="{t}" loading="lazy" alt="{e(cap)}"></a>'
                f'<figcaption>{e(cap)}</figcaption></figure>')
    return f'<a class="tile{fit}" href="{u}" data-lb><img src="{t}" loading="lazy" alt=""></a>'


def vid_tile(m, pre):
    if m[0] == "video":
        v = f"{pre}assets/video/{m[1]}"
        src, poster = v + ".mp4", v + ".jpg"
    else:
        src, poster = WIXV.format(m[1]), WIX.format(m[2])
    return f'<div class="vtile"><video src="{src}" poster="{poster}" controls muted loop playsinline preload="none"></video></div>'


def gallery(media, pre):
    secs, cur = [], [None, []]
    for m in media:
        if isinstance(m, tuple) and m[0] == "section":
            if cur[1] or cur[0]:
                secs.append(cur)
            cur = [m[1], []]
        else:
            cur[1].append(m)
    secs.append(cur)
    out = []
    for title, items in secs:
        vids = [m for m in items if isinstance(m, tuple) and m[0] in ("video", "wixvideo")]
        imgs = [m for m in items if m not in vids]
        h = f'<h2 class="gs-h">{e(title)}</h2>' if title else ""
        v = f'<div class="vgrid">{"".join(vid_tile(m, pre) for m in vids)}</div>' if vids else ""
        cls = "igrid one" if len(imgs) == 1 and not vids and len(secs) == 1 else "igrid"
        i = f'<div class="{cls}">{"".join(img_tile(m, pre) for m in imgs)}</div>' if imgs else ""
        out.append(f'<section class="gsec">{h}{v}{i}</section>')
    nav = ""
    if sum(1 for t, _ in secs if t) > 2:
        nav = '<nav class="gs-nav mono">' + "".join(
            f'<a href="#s{n}">{e(t)}</a>' for n, (t, _) in enumerate(secs) if t) + "</nav>"
        out = [o.replace('<section class="gsec">', f'<section class="gsec" id="s{n}">', 1) for n, o in enumerate(out)]
    return nav + '<div class="gallery2">' + "".join(out) + "</div>"


def cover(p, pre):
    for m in p["media"]:
        if isinstance(m, tuple) and m[0] == "section":
            continue
        if isinstance(m, str):
            return f"{pre}assets/img/{m}"
        if m[0] == "img":
            return f"{pre}assets/img/{m[1]}"
        if m[0] == "wix":
            return WIX.format(m[1])
        if m[0] == "video":
            return f"{pre}assets/video/{m[1]}.jpg"
        if m[0] == "wixvideo":
            return WIX.format(m[2])


def page(title, body, pre, desc=None, active="", url="", image=None):
    desc = desc or INTRO
    t = f"{title} | {SITE['name']}" if title else f"{SITE['name']} | Mechanical Engineering Portfolio"
    nav = "".join(
        f'<a href="{pre}{h}"{" class=on" if active == k else ""}>{n}</a>'
        for k, h, n in [("about", "#about", "About"), ("exp", "#experience", "Experience"),
                        ("proj", "#projects", "Projects"), ("contact", "#contact", "Contact")])
    nav = nav.replace(f'href="{pre}#', f'href="{pre}index.html#') if pre else nav
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc[:300])}">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc[:300])}">
<link rel="canonical" href="https://{SITE['domain']}/{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(SITE['name'])}">
<meta property="og:url" content="https://{SITE['domain']}/{url}">
<meta property="og:image" content="https://{SITE['domain']}/{image or 'assets/og-card.jpg'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(t)}">
<meta name="twitter:description" content="{e(desc[:200])}">
<meta name="twitter:image" content="https://{SITE['domain']}/{image or 'assets/og-card.jpg'}">
<script data-goatcounter="https://{SITE['goatcounter']}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/site.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{pre}index.html"><span class="mark">CO</span>{e(SITE['name'])}</a>
<nav>{nav}<a class="btn sm" href="{pre}{SITE["resume"]}" target="_blank" rel="noopener">Resume</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
<span>© {e(SITE['full_name'])}</span>
<span><a href="mailto:{SITE['email']}">{SITE['email']}</a></span>
</div></footer>
<div class="lb" hidden><button class="lb-x" aria-label="Close">×</button><button class="lb-p" aria-label="Previous">‹</button><img alt=""><button class="lb-n" aria-label="Next">›</button></div>
<script src="{pre}assets/site.js"></script>
</body>
</html>
"""


def card(p, pre):
    f = " feat" if p.get("featured") else ""
    sub = f'<p class="csub">{e(p["sub"])}</p>' if p.get("sub") and f else ""
    return (f'<a class="card{f}" data-cat="{p["cat"]}" href="{pre}portfolio-collections/{p["cat"]}/{p["slug"]}/">'
            f'<div class="thumb"><img src="{thumb(cover(p, "")[0:], pre, 900)}" loading="lazy" alt=""></div>'
            f'<div class="meta"><span class="tag">{e(CATNAME[p["cat"]])}</span><span class="yr">{e(p["year"])}</span></div>'
            f'<h3>{e(p["title"])}</h3>{sub}</a>')


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def home():
    pre = ""
    exp = "".join(
        f'<div class="job"><div class="when">{e(x["when"])}</div><div><h3>{e(x["role"])}</h3>'
        f'<div class="org">{e(x["org"])}</div><p>{e(x["text"])}</p></div></div>' for x in EXPERIENCE)
    edu = "".join(f'<div class="edu"><h3>{e(a)}</h3><div class="org">{e(b)}</div><div class="when">{e(c)}</div></div>'
                  for a, b, c in EDUCATION)
    chips = '<button class="chip on" data-f="all">All</button>' + "".join(
        f'<button class="chip" data-f="{k}">{e(n)}</button>' for k, n, _ in CATEGORIES)
    cards = "".join(card(p, pre) for p in sorted(PROJECTS, key=lambda q: (not q.get("featured"), q["slug"] != "me-460-senior-design")))
    strip = lambda L: "".join(f'<a href="assets/img/{x}" data-lb="{i}"><img src="{thumb("assets/img/" + x, "", 900)}" loading="lazy" alt=""></a>'
                              for i, x in enumerate(L))
    body = f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow mono">{e(SITE['tagline'])}</p>
    <h1>Hi, I'm Colin O'Byrne.</h1>
    <p class="lead">{e(INTRO)}</p>
    <div class="cta"><a class="btn" href="#projects">View projects</a><a class="btn ghost" href="#contact">Get in touch</a></div>
    <ul class="facts mono"><li>Design</li><li>CNC machining</li><li>CAD / CAM</li><li>Prototyping</li></ul>
  </div>
  <div class="portrait"><img src="assets/img/{HEADSHOT}" alt="Colin O'Byrne"></div>
</div></section>

<section id="about" class="sec"><div class="wrap two">
  <div><p class="eyebrow mono">01 / About</p><h2>My path in mechanical engineering</h2></div>
  <div class="prose">{''.join(f'<p>{e(x)}</p>' for x in ABOUT)}</div>
</div></section>

<section id="experience" class="sec alt"><div class="wrap">
  <p class="eyebrow mono">02 / Experience</p><h2>Work experience</h2>
  <div class="jobs">{exp}</div>
  <div class="strip">{strip(PHOTOS_WORK)}</div>
</div></section>

<section id="projects" class="sec"><div class="wrap">
  <p class="eyebrow mono">03 / Projects</p><h2>Projects</h2>
  <div class="chips">{chips}</div>
  <div class="grid">{cards}</div>
</div></section>

<section id="education" class="sec alt"><div class="wrap two">
  <div><p class="eyebrow mono">04 / Education</p><h2>Education</h2>
  <img class="edu-photo" src="{thumb("assets/img/" + EDU_PHOTO, "", 1000)}" loading="lazy" alt=""></div>
  <div class="edus">{edu}</div>
</div></section>

<section id="outside" class="sec"><div class="wrap">
  <p class="eyebrow mono">05 / Outside of engineering</p><h2>Outside of engineering</h2>
  <div class="strip">{strip(PHOTOS_OUTSIDE)}</div>
</div></section>

<section id="contact" class="sec dark"><div class="wrap two">
  <div><p class="eyebrow mono">06 / Contact</p><h2>Get in touch</h2><p class="lead">Reach out about any opportunities or just to connect!</p></div>
  <div class="contact">
    <a class="row" href="mailto:{SITE['email']}"><span class="mono">Email</span>{SITE['email']}</a>
    <a class="row" href="tel:{SITE['phone_href']}"><span class="mono">Phone</span>{e(SITE['phone'])}</a>
    {f'<a class="row" href="{SITE["linkedin"]}" target="_blank" rel="noopener"><span class="mono">LinkedIn</span>Profile</a>' if SITE['linkedin'] else ''}
    <a class="row" href="{SITE['resume']}" target="_blank" rel="noopener"><span class="mono">Resume</span>Download PDF</a>
  </div>
</div></section>
"""
    write("index.html", page(None, body, pre, active=""))


def category(cat, name, blurb):
    pre = "../../"
    ps = [p for p in PROJECTS if p["cat"] == cat]
    body = f"""<section class="sec pagehead"><div class="wrap">
<a class="back mono" href="{pre}index.html#projects">← All projects</a>
<h1>{e(name)}</h1><p class="lead">{e(blurb)}</p>
<div class="grid">{''.join(card(p, pre) for p in sorted(ps, key=lambda q: (not q.get("featured"), q["slug"] != "me-460-senior-design")))}</div></div></section>"""
    write(f"portfolio-collections/{cat}/index.html", page(name, body, pre, blurb, url=f"portfolio-collections/{cat}/"))


def project(p, prev, nxt):
    pre = "../../../"
    cov = cover(p, "")
    media = list(p["media"])
    for k, m in enumerate(media):  # don't repeat the cover image in the gallery
        if (isinstance(m, str) and "assets/img/" + m == cov) or (isinstance(m, tuple) and m[0] == "img" and "assets/img/" + m[1] == cov):
            media.pop(k)
            break
    gal = gallery(media, pre)
    hero = "" if cov.startswith("assets/video/") else (
        f'<a class="phero" href="{pre}{cov}" data-lb><img src="{pre}{cov}" alt="{e(p["title"])}"></a>')
    facts = p.get("facts") or []
    fbox = ('<aside class="facts-box">' + "".join(f'<div><span class="mono">{e(a)}</span><p>{e(b)}</p></div>' for a, b in facts)
            + '</aside>') if facts else ""
    def link(q, label):
        if not q:
            return "<span></span>"
        return (f'<a class="pn" href="{pre}portfolio-collections/{q["cat"]}/{q["slug"]}/"><span class="mono">{label}</span>'
                f'{e(q["title"])}</a>')
    body = f"""<article class="sec pagehead"><div class="wrap">
<a class="back mono" href="{pre}portfolio-collections/{p['cat']}/">← {e(CATNAME[p['cat']])}</a>
<div class="phead"><h1>{e(p['title'])}</h1><span class="yr mono">{e(p['year'])}</span></div>
{f'<p class="psub mono">{e(p["sub"])}</p>' if p.get("sub") else ''}
{('<div class="stats">' + ''.join(f'<div class="stat"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in p["stats"]) + '</div>') if p.get("stats") else ''}
{('<div class="gallery2">' + hero + '</div>') if hero else ''}
<div class="pbody"><div><div class="prose narrow">{''.join(f'<p>{e(x)}</p>' for x in p['text'])}</div>
{f'<a class="btn ghost doc" href="{pre}{p["doc"][0]}" target="_blank" rel="noopener">{e(p["doc"][1])}</a>' if p.get("doc") else ''}</div>{fbox}</div>
{gal}
<nav class="pnav">{link(prev, '← Previous')}{link(nxt, 'Next →')}</nav>
</div></article>"""
    write(f"portfolio-collections/{p['cat']}/{p['slug']}/index.html", page(p["title"], body, pre, " ".join(p["text"]),
          url=f"portfolio-collections/{p['cat']}/{p['slug']}/", image=cov))


if __name__ == "__main__":
    home()
    for c in CATEGORIES:
        category(*c)
        ps = [p for p in PROJECTS if p["cat"] == c[0]]
        for i, p in enumerate(ps):
            project(p, ps[i - 1] if i else None, ps[i + 1] if i + 1 < len(ps) else None)
    for old in ["cnc-mill-maintenance", "cold-saw-maintenance", "vinyl-numbering-on-haass"]:
        write(f"portfolio-collections/epic-projects/{old}/index.html",
              '<!DOCTYPE html><link rel="canonical" href="../lab-upkeep/"><meta http-equiv="refresh" content="0; url=../lab-upkeep/">')
    write("portfolio/index.html", '<!DOCTYPE html><meta http-equiv="refresh" content="0; url=../index.html#projects">')
    print("built", len(PROJECTS), "projects")
