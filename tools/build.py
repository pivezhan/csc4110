#!/usr/bin/env python3
"""Builds the website: src/ -> docs/.  Python's standard library is all it needs.

  python3 tools/build.py            the page and every lecture
  python3 tools/build.py 16 17      only these lectures, and the page that leads to them
  python3 tools/build.py page       only the page
  python3 tools/build.py --draft    also docs/draft.html, with the names in drafts/teams.json (never committed)

A lecture source holds front matter and one block per slide:
  ## Title {#s02 .auto .loose}
  ```{=html}
  ...the slide...
  ```
"""

import html
import json
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / 'src', ROOT / 'docs'
COURSE = json.loads((SRC / 'course.json').read_text())
LECTURES = [s for s in COURSE['stops'] if s['kind'] == 'lecture']
SLIDE = re.compile(r'^## (.*?) \{([^}]*)\}\n+```\{=html\}\n(.*?)\n```', re.S | re.M)

ICON = {
    'home': '<path d="M3.5 11.5 12 4l8.500 7.500M6 10v9.500h4.500V14h3v5.500H18V10"/>',
    'list': '<path d="M8 6h12M8 12h12M8 18h12M3.500 6h.01M3.500 12h.01M3.500 18h.01"/>',
    'full': '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    'prev': '<path d="m14.500 5-7 7 7 7"/>',
    'next': '<path d="m9.500 5 7 7-7 7"/>',
    'book': '<path d="M12 6.500C10 5 7 4.500 3.500 5v13.500C7 18 10 18.500 12 20c2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500V20"/>',
    'work': '<path d="m4 20 1.200-4.700L16.500 4a2.100 2.100 0 0 1 3 0l.500.500a2.100 2.100 0 0 1 0 3L8.700 18.800zM14.500 6l3.500 3.500"/>',
    'out': '<path d="M8 5H5v14h14v-3M12.500 4H20v7.500M20 4l-9.500 9.500"/>',
    'go': '<path d="M8 5.500v13l10.500-6.500z"/>',
    'less': '<path d="M15 7v10l-8-5z"/>',
    'onward': '<path d="M9 7v10l8-5z"/>',
    'stop': '<path d="M7 6h3v12H7zM14 6h3v12h-3z"/>',
}


def icon(name, cls=''):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"{f" class={cls}" if cls else ""}>{ICON[name]}</svg>'


def fresh(name, place=OUT):
    """The address of a file with a mark of its content: once the file changes, no browser shows the copy it has stored."""
    return f'{name}?v={zlib.crc32((place / name).read_bytes()):08x}'


def drawings(text):
    """Where the drawings of a slide start and end. A drawing may hold further ones."""
    spans, depth, start = [], 0, 0
    for m in re.finditer(r'<svg\b|</svg>', text):
        if m[0] == '</svg>':
            depth -= 1
            if not depth:
                spans.append((start, m.end()))
        else:
            start = start if depth else m.start()
            depth += 1
    return spans


# ---------- a wide drawing on a phone ----------
TAG = re.compile(r'<!--.*?-->|<(/?)([\w:]+)((?:\s+[\w:-]+(?:="[^"]*")?)*)\s*(/?)>|[^<]+', re.S)


def parts(text):
    """The elements of a drawing, each as [name, attributes, what is in it]."""
    open_ = [['', '', []]]
    for m in TAG.finditer(text):
        if m[1]:
            open_.pop()
            continue
        part = [m[2], m[3], []] if m[2] else m[0]
        open_[-1][2].append(part)
        if m[2] and not m[4]:
            open_.append(part)
    return open_[0][2]


def written(nodes):
    return ''.join(
        n if isinstance(n, str) else f'<{n[0]}{n[1]}>{written(n[2])}</{n[0]}>' if n[2] else f'<{n[0]}{n[1]}/>'
        for n in nodes
    )


def spot(node):
    """Where a part of a drawing stands: its middle, or where its words or its line begin."""
    name, attrs, inside = node
    at = lambda key: float((re.search(rf'\s{key}="(-?[\d.]+)', attrs) or [0, 0])[1])  # noqa: E731
    if name in ('rect', 'image', 'svg'):
        return at('x') + at('width') / 2, at('y') + at('height') / 2
    if name in ('circle', 'ellipse'):
        return at('cx'), at('cy')
    if name == 'line':
        return (at('x1') + at('x2')) / 2, (at('y1') + at('y2')) / 2
    start = re.search(r'\s(?:d|points)="[M\s]*(-?[\d.]+)[\s,]+(-?[\d.]+)', attrs)
    if start:
        return float(start[1]), float(start[2])
    first = next((n for n in inside if not isinstance(n, str)), None)
    return spot(first) if first and not re.search(r'\sx="', attrs) else (at('x'), at('y'))


def without(nodes, mark):
    kept = [n for n in nodes if isinstance(n, str) or mark not in n[1]]
    return [n if isinstance(n, str) else [*n[:2], without(n[2], mark)] for n in kept]


def moved(nodes, moves):
    """The same parts, each where a phone has it. The parts of a step stay in its group."""
    result = []
    for n in nodes:
        if isinstance(n, str) or n[0] == 'defs' or 'on-phone' in n[1]:
            result.append(n)
        elif n[0] == 'g' and 'transform=' not in n[1]:
            result.append([n[0], n[1], moved(n[2], moves)])
        else:
            x, y = spot(n)
            by = next((m[4:] for m in moves if m[0] <= x <= m[2] and m[1] <= y <= m[3]), [0, 0])
            shift = f' transform="translate({by[0]:g} {by[1]:g})"'
            if not any(by):
                result.append(n)
            elif result and result[-1][0] == 'g' and result[-1][1] == shift:
                result[-1][2].append(n)
            else:
                result.append(['g', shift, [n]])
    return result


def upright(text):
    """Every drawing that would be too small on a phone held upright gets a second arrangement there: its parts stand
    one below the other. data-phone="440 408 | 440 0 880 130 > -440 132" gives its size on the phone, then the parts
    that move (from x, y to x, y) and how far. on-wide and on-phone mark what only one of the two shows."""
    out, at = '', 0
    for a, b in drawings(text):
        drawing = text[a:b]
        note = re.search(r'\sdata-phone="([^"]*)"', drawing)
        if not note:
            continue
        size, *moves = ([float(x) for x in re.findall(r'-?[\d.]+', p)] for p in note[1].split('|'))
        [[_, attrs, inside]] = parts(drawing.replace(note[0], '', 1))
        wide = attrs.replace('class="fig', 'class="fig on-wide', 1)
        phone = re.sub(r'\s(style|width|height)="[^"]*"', '', attrs.replace('class="fig', 'class="fig on-phone', 1))
        phone = re.sub(r'viewBox="[^"]*"', f'viewBox="0 0 {size[0]:g} {size[1]:g}"', phone)
        out += f'{text[at:a]}<svg{wide}>{written(without(inside, "on-phone"))}</svg>\n'
        out += f'<svg{phone}>{written(moved(without(inside, "on-wide"), moves))}</svg>'
        at = b
    return out + text[at:]


def own_ids(text, slide, seen):
    """Renames the ids that an earlier drawing uses already: an arrow whose head is in a hidden slide has no head."""
    out, at = '', 0
    for n, (a, b) in enumerate(drawings(text), 1):
        drawing = text[a:b]
        ids = set(re.findall(r'\sid="([^"]+)"', drawing))
        for i in ids & seen:
            drawing = re.sub(rf'(?<=["#]){re.escape(i)}(?=[")])', f'{slide}-{n}-{i}', drawing)
        seen |= ids
        out += text[at:a] + drawing
        at = b
    return out + text[at:]


def slides(text):
    out, seen = [], set()
    for title, attrs, inner in SLIDE.findall(text):
        name = re.search(r'#(\w+)', attrs)[1]
        cls = ' '.join(re.findall(r'\.([\w-]+)', attrs))

        # photos with a depth map lean with the pointer
        def depth(m):
            z = m[2].replace('.webp', '.z.webp')
            return f'{m[1]}="{m[2]}" data-z="{z}"' if (OUT / 'lectures' / z).exists() else m[0]

        inner = re.sub(r'(src|href)="(img/[^"]+\.webp)"', depth, inner)
        inner = own_ids(upright(inner), name, seen)
        title = re.sub(r"(?<=\w)'(?=\w)", '’', title)
        out.append(f'<section id="{name}" class="{cls}">\n<h2>{title}</h2>\n{inner}\n</section>')
    named = len(re.findall(r'^## ', text, re.M))
    if named != len(out):
        raise ValueError(f'{named} slides have a title, but only {len(out)} can be read')
    return out


def helped():
    """The two AI models that did the most, for a line that has no room for the whole statement."""
    return 'AI used: ' + ', '.join(m[0] for m in COURSE['ai'][:2])


def signed(slide):
    """The first slide of a lecture names the AI models, above its sources."""
    line = f'<div class="ai"><a href="../index.html#ai">{helped()} and earlier Claude models</a></div>\n'
    notes = re.search(r'<div class="(?:abbr|refs)\b', slide)
    at = notes.start() if notes else slide.rindex('</section>')
    return slide[:at] + line + slide[at:]


def taught(s):
    """The slides of a lecture."""
    raw = (SRC / 'lectures' / f'{s["deck"]}_interactive.qmd').read_text()
    return slides(raw[raw.index('\n---', 4) + 4 :])


def lecture(i):
    s = LECTURES[i]
    body = taught(s)
    body[0] = signed(body[0])
    e = html.escape
    after = LECTURES[i + 1] if i + 1 < len(LECTURES) else None
    more = f' data-next="{after["deck"]}_interactive.html" data-next-name="{e(after["label"])}"' if after else ''
    lib = lambda name: fresh(f'lib/{name}', OUT / 'lectures')  # noqa: E731
    scenes = ''
    if any('data-scene=' in x for x in body):  # slides that play: loaded before the player
        scenes = f'<script src="{lib("scenes.js")}"></script>\n'
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(s['title'])} · {COURSE['code']}</title>
<meta name="description" content="Lecture {s['n']} of {COURSE['code']} {COURSE['title']}, {COURSE['term']}: {e(s['title'])}.">
<meta name="theme-color" content="#00342e">
<link rel="stylesheet" href="{lib('deck.css')}">
</head>
<body data-id="{s['id']}"{more}>
<header class="top">
<a class="home" href="../index.html" aria-label="Home">{icon('home')}</a>
<p class="what"><b>{e(s['title'])}</b><span>{e(s['dates'])}</span></p>
<p class="tip">Click a picture to zoom in, a sentence to play its part</p>
<button class="lister" type="button" aria-label="All slides">{icon('list')}</button>
<button class="full" type="button" aria-label="Full screen">{icon('full')}</button>
</header>
<nav class="list" aria-label="Slides"></nav>
<main id="stage"><div class="reveal"><div class="slides">
{chr(10).join(body)}
</div></div></main>
<footer class="foot">
<button class="prev" type="button" aria-label="Previous slide">{icon('prev')}</button>
<button class="play" type="button">{icon('go', 'go')}{icon('stop', 'stop')}</button>
<div class="steps"><button class="less" type="button" aria-label="One step back">{icon('less')}</button>
<div class="marks" role="group" aria-label="Steps of this slide"></div>
<button class="onward" type="button" aria-label="One step on">{icon('onward')}</button></div>
<span class="count"></span>
<button class="next" type="button"><span></span>{icon('next')}</button>
</footer>
{scenes}<script src="{lib('deck.js')}"></script>
</body>
</html>
'''
    (OUT / 'lectures' / f'{s["deck"]}_interactive.html').write_text(page)
    return s['n'], len(body), len(page)


# ---------- the board game on a page of its own ----------
SITE = 'https://pivezhan.github.io/csc4110/'
HOST = next(s for s in LECTURES if s['id'] == 'requirements')  # the lecture that the game belongs to


def boards():
    """The two boards of the lecture, each as its drawing, its sentences, its chat room and its sources."""
    found = []
    for slide in (x for x in taught(HOST) if 'data-scene="board"' in x):
        a, b = drawings(slide)[0]
        drawing, colours = slide[a:b], iter(('red', 'blue'))
        says = [
            f'<b>{re.sub(" +", " ", name)}:</b> {text}'
            for text, name in re.findall(
                r'<g class="rule[^>]*data-no="[1-9]\d*" data-says="([^"]+)">.*?<text[^>]*>([^<]+)<', drawing
            )
        ]
        says = says or re.findall(r'<li class="fragment[^>]*>(.*?)</li>', slide)
        # the portraits of the players are cut out: the lectures share one large picture of everybody
        drawing = re.sub(
            r'<svg( x="[^>]*?)viewBox="[^"]*"><image href="lib/faces.webp"[^>]*/></svg>',
            lambda m, colours=colours: f'<image href="{next(colours)}.webp"{m[1].rstrip()}/>',
            drawing,
        )
        chat = re.search(r'<div class="chat no-zoom".*?\n</div>', slide, re.S)
        chat = re.sub(r' style="[^"]*"', '', chat[0], count=1) if chat else ''
        refs = re.search(r'<div class="refs">(.*?)</div>', slide)[1]
        found.append((drawing.replace('="lib/', '="../lectures/lib/'), says, chat, refs.split(' · ')))
    return found


def game():
    """docs/game/: the board game without the lecture around it, for a link that somebody shares or a frame."""
    title = 'What must this game do, and how well?'
    what = f'Toss the dice: every stop shows one requirement of the game, functional or non-functional. From {COURSE["title"]}, {COURSE["code"]}, at {COURSE["school"]}.'
    seen = 'A wooden board game seen from above: toy houses, stations and airports around a green field with the rule of the last toss, and below it two dice beside a button that says Toss.'
    kinds = (('functional', 'Functional', 'what it does'), ('non-functional', 'Non-functional', 'how well it does it'))
    basis = re.search(r'based on [^·<]+', taught(HOST)[0])[0].strip()
    tabs, panels, sources = '', '', [f'Lecture {HOST["n"]} is {basis}']
    for (drawing, says, chat, refs), (name, kind, means) in zip(boards(), kinds):
        first = name == kinds[0][0]
        tabs += f'\n<button type="button" role="tab" id="tab-{name}" data-name="{name}" aria-controls="board-{name}" aria-selected="{str(first).lower()}"><b>{kind}</b> <span>{means}</span></button>'
        panels += f"""
<section id="board-{name}" role="tabpanel" aria-labelledby="tab-{name}"{' class="present"' if first else ''}>
{drawing}
<div class="beside">{chat}<ul>
{chr(10).join(f'<li>{x}</li>' for x in says)}
</ul></div>
</section>"""
        sources += refs
    lib = lambda name: '../lectures/' + fresh(f'lib/{name}', OUT / 'lectures')  # noqa: E731
    own = lambda name: fresh(name, OUT / 'game')  # noqa: E731
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{what}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{what}">
<meta property="og:url" content="{SITE}game/">
<meta property="og:image" content="{SITE}game/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{seen}">
<meta name="twitter:card" content="player">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{what}">
<meta name="twitter:image" content="{SITE}game/card.jpg">
<meta name="twitter:image:alt" content="{seen}">
<meta name="twitter:player" content="{SITE}game/">
<meta name="twitter:player:width" content="480">
<meta name="twitter:player:height" content="480">
<meta name="theme-color" content="#00342e">
<link rel="icon" href="../icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{lib('deck.css')}">
<link rel="stylesheet" href="{own('game.css')}">
</head>
<body>
<div class="reveal">
<header><h1>{title}</h1>
<p>Toss the dice. Every stop shows one requirement of the game.</p></header>
<div class="kinds" role="tablist" aria-label="Kinds of requirements">{tabs}
</div>
<main>{panels}
</main>
<footer><p>From {out(SITE, f'{COURSE["title"]}, {COURSE["code"]}')}, {COURSE['school']}, by {COURSE['instructor']}.</p>
<p>Share it freely and {out('https://github.com/pivezhan/csc4110#cite-this-work', 'name the source')} ({out('https://creativecommons.org/licenses/by/4.0/', 'CC BY 4.0')}). {out(SITE + '#ai', helped())}.</p>
<p class="sources">{' · '.join(dict.fromkeys(sources))}</p></footer>
</div>
<script src="{lib('scenes.js')}"></script>
<script src="{own('game.js')}"></script>
</body>
</html>
"""
    (OUT / 'game' / 'index.html').write_text(page)
    return len(page)


# ---------- the page ----------
def e(s):
    return html.escape(str(s), quote=True)


def cells(sheet):
    """How many states a sheet holds. They are square, and their depth maps make a second row. The size is in the WebP header."""
    b = (OUT / sheet).read_bytes()[:30]
    number = lambda start, end: int.from_bytes(b[start:end], 'little')  # noqa: E731
    if b[12:16] == b'VP8X':
        width, height = 1 + number(24, 27), 1 + number(27, 30)
    elif b[12:16] == b'VP8 ':
        width, height = number(26, 28) & 0x3FFF, number(28, 30) & 0x3FFF
    else:
        width, height = 1 + (number(21, 25) & 0x3FFF), 1 + (number(21, 25) >> 14 & 0x3FFF)
    return 2 * width // height


def plantuml(code):
    """The address of a diagram in PlantUML's own editor."""
    abc = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
    z = zlib.compress(code.encode(), 9)[2:-4]
    z += bytes(-len(z) % 3)
    return 'https://www.plantuml.com/plantuml/uml/' + ''.join(
        abc[n >> s & 63]
        for i in range(0, len(z), 3)
        for n in [int.from_bytes(z[i : i + 3], 'big')]
        for s in (18, 12, 6, 0)
    )


def out(url, text, cls=''):
    away = ' target="_blank" rel="noopener"' if url.startswith('http') or url.endswith('.pdf') else ''
    return f'<a{f" class={cls}" if cls else ""} href="{e(url)}"{away}>{text}</a>'


def count(exercises):
    if len(exercises) > 1:
        return f'{len(exercises)} exercises'
    return exercises[0][0] if exercises else ''


def shown(s):
    """What the picture shows at rest, in words."""
    return s.get('still') or s['ideas'][min(s['rest'], len(s['ideas']) - 1)][2]


def pic(name, rest, img, sheet=None):
    """A round picture: the still one, and the address of its sheet with all states and their depth."""
    sheet = sheet or f'pics/{name}.webp'
    return f'<span class="pic" data-sheet="{sheet}" data-cells="{cells(sheet)}" data-rest="{rest}">{img}</span>'


def place(s):
    lecture, k = s['kind'] == 'lecture', s['id']
    r, w = s.get('reading'), s.get('work')
    ex = [x[1:] for x in s.get('exercises', [])]
    second = w['title'] if w else count(ex)
    data = f' data-id="{k}" data-title="{e(s["title"])}" data-dates="{e(s["dates"])}"'
    data += (
        f' data-deck="{s["deck"]}" data-ideas="{e(json.dumps([x[:2] for x in s["ideas"]], ensure_ascii=False))}" data-tasks="{e(json.dumps(ex, ensure_ascii=False))}"'
        if lecture
        else f' data-text="{e(s["text"])}"'
    )
    if w:
        data += f' data-handout="{e(w["title"])}" data-what="{e(w["what"])}"'
    href = fresh(f'lectures/{s["deck"]}_interactive.html') if lecture else '#projects'
    marks = ''
    if r:
        marks += f'\n<a class="mark read{" more" if r.get("further") else ""}" href="#read-{k}" tabindex="-1" title="{e(r["title"])}"><span class="sr">Reading: {e(r["title"])}</span>{icon("book", "i")}</a>'
    if ex:
        marks += f'\n<a class="mark work" href="#work-{k}" tabindex="-1" title="{e(second)}"><span class="sr">Assignment: {e(second)}</span>{icon("work", "i")}</a>'
    month = f'<i class="month" aria-hidden="true">{s["month"]}</i>' if 'month' in s else ''
    name = (
        f'<span class="a">{e(s["label"])}</span>'
        + (f'<span class="b">{e(second)}</span>' if lecture else '')
        + f'<small>{e(s["dates"])}</small>'
    )
    img = f'<img src="pics/{k}-s.webp" srcset="pics/{k}-t.webp 210w, pics/{k}-s.webp 480w" sizes="(max-width: 760px) 70px, 240px" width="480" height="480" alt="{e(shown(s) if lecture else s["alt"])}">'
    return f"""<li class="place {s['kind']}{' has' if w else ''} t{s.get('tone', 4)}"{data}>{month}
<a class="bead" href="{href}">{pic(k if lecture else 'teamwork', s['rest'], img)}<b class="name">{name}</b></a>{marks}
</li>"""


def called(t):
    """The project's own name once its whole team has agreed, until then what it is."""
    return e(t.get('name', t['title']))


def team(t):
    """The picture of a project. A click opens its overview."""
    k, at = t['id'], f'projects/{t["id"]}'
    img = f'<img src="{at}-s.webp" srcset="{at}-t.webp 210w, {at}-s.webp 480w, {at}.webp 960w" sizes="(max-width: 760px) 110px, 240px" width="480" height="480" alt="{e(t["alt"])}" loading="lazy">'
    return f"""<li class="place team" data-id="project-{k}" data-title="{called(t)}" data-text="{e(t['problem'])}">
<a class="bead" href="#project-{k}">{pic(k, 0, img, f'{at}.webp')}<b class="name"><span class="a">{called(t)}</span></b></a>
</li>"""


def overview(t):
    """What a project is about: its problem, what the team built, and what came out of it."""
    parts = ''.join(
        f'\n<div><dt>{name}</dt><dd>{e(t[key])}</dd></div>'
        for name, key in (('Problem', 'problem'), ('What it does', 'does'), ('Final output', 'output'))
    )
    repo = out(t['repo'], 'Repository' + icon('out', 'i'), 'go') if t.get('repo') else ''
    return f"""<article class="view overview" id="project-{t['id']}"><div class="brief">
<h2 tabindex="-1">{called(t)}</h2>
<dl>{parts}
</dl>
<div class="foot">{repo}<p>Photo: {out(t['source'], e(t['by']))}, {out(t['licence_url'], e(t['licence']))}, cropped</p></div>
</div></article>"""


def tome(s):
    r, k = s['reading'], s['id']
    spine, title = (re.sub(r'(?<=[a-z]{6})(?=[A-Z])', '<wbr>', e(r[x])) for x in ('spine', 'title'))  # AddressSanitizer
    return f"""<li data-id="{k}"><a class="tome t{s['tone']}{' further' if r.get('further') else ''}" href="#read-{k}" aria-label="{e(r['title'])}, {e(r['by'])}. Reading for {e(s['title'])}"><span class="spine" aria-hidden="true"><b>{spine}</b><span>{e(r['short'])}</span></span><span class="front" aria-hidden="true"><b>{title}</b><span>{e(r['by'])}</span><img src="pics/{k}-s.webp" width="480" height="480" alt="" loading="lazy"></span></a></li>"""


def reading(s):
    r, k = s['reading'], s['id']
    look = ''
    for text, where, url in r['look']:
        inner = f'<b>{e(text)}</b>' + (f'<span>{e(where)}</span>' if where else '')
        look += f'\n<li>{out(url, inner)}</li>' if url else f'\n<li><div>{inner}</div></li>'
    lists = ''.join(
        f'\n<h3>{h}</h3>\n<ul>'
        + ''.join(f'<li>{out(u, e(n))} <span>{e(by)}</span></li>' for n, u, by in items)
        + '</ul>'
        for h, items in (('More', s['more']), ('Watch', s['videos']))
        if items
    )
    right = (
        f'<h3>What to look for</h3>\n<ol class="look">{look}\n</ol>\n<div class="also">{lists}</div>'
        if look
        else f'<div class="also only">{lists}</div>'
    )
    return f"""<article class="view" id="read-{k}">
<div class="open t{s['tone']}">
<div class="leaf"><p class="kind">{'Further reading' if r.get('further') else 'Reading'}: {e(s['title'])}</p>
<h2 tabindex="-1">{e(r['title'])}</h2>
<p class="by">{e(r['by'])}</p>
{out(r['url'], ('Read it' if r['free'] else 'About the book') + icon('out', 'i'), 'go')}
<div class="plate">{pic(k, s['rest'], f'<img src="pics/{k}-s.webp" width="480" height="480" alt="" loading="lazy">')}</div></div>
<div class="leaf">{right}</div>
</div>
</article>"""


def diagram(name, code):
    """A drawing of files/, written into the page, so that its words stand in the page's own font. A click shows it large.
    Its size goes along, and the width at which its smallest words are 11 px high."""
    text = (OUT / 'files' / f'{name}.svg').read_text().strip()
    wide, high = (int(x) for x in re.search(r'viewBox="0 0 (\d+) (\d+)"', text).groups())
    words = min(float(x) for x in re.findall(r'font-size="([\d.]+)"', text))
    size = f'--w:{wide};--h:{high};--least:{wide * 11 / words:.0f}px'
    text = text.replace('<svg ', '<svg aria-hidden="true" ', 1)
    button = f'<button class="draw" type="button" aria-label="Enlarge the diagram that this code draws">{text}</button>'
    return f'<figure style="{size}">{button}{out(plantuml(code), "Open it in the editor")}</figure>'


def amount(n):
    """How the pictures of n exercises are laid out."""
    return 'one' if n == 1 else 'some' if n < 4 else 'more' if n < 7 else 'many'


def work(s):
    k, w, ex = s['id'], s.get('work'), s['exercises']
    sheet = ''
    if w:
        tabs = panels = ''
        for step, part in enumerate(w['parts'], 1):
            name, points, code = part[:3]
            drawn = part[3] if len(part) > 3 else ''
            tabs += f'<button type="button" role="tab" id="t-{k}-{step}" aria-controls="p-{k}-{step}"><i>{step}</i><b>{e(name)}</b></button>'
            shown = '\n'.join(
                f'<span class="d">{e(x)}</span>' if x.startswith('# ') and not drawn else e(x) for x in code.split('\n')
            )
            block = (
                f'<div class="code"><button class="copy" type="button">Copy</button><pre tabindex="0" role="region" aria-label="Code">{shown}</pre></div>'
                if code
                else ''
            )
            if drawn:
                block = f'<div class="drawn">{block}{diagram(drawn, code)}</div>'
            panels += f'\n<div class="part" role="tabpanel" id="p-{k}-{step}" aria-labelledby="t-{k}-{step}" data-name="{e(name)}"><ul>{"".join(f"<li>{e(p)}</li>" for p in points)}</ul>{block}</div>'
        sheet = f"""<section class="sheet"><p class="kind">Assignment</p>
<h2 tabindex="-1">{e(w['title'])}</h2><p class="by">{e(w['what'])}</p>
<div class="steps" role="tablist" aria-label="Steps">{tabs}</div>{panels}
<p class="links">{' '.join(out(u, e(n)) for n, u in w['links'])}</p></section>
"""
    head = (
        '<h3>In the lecture</h3>'
        if w
        else f'<h2 tabindex="-1">{"Try it in the lecture" if len(ex) == 1 else "Try them in the lecture"}</h2>'
    )
    tries = ''.join(
        f'\n<li><a class="try" href="#{k}-{sl}"><img src="thumbs/{k}-{sl}.webp" width="480" height="360" alt="" loading="lazy"><b>{e(n)}</b><span>{e(task)}</span></a></li>'
        for sl, n, task in ex
    )
    n = len(ex)
    if w:
        cls = 'both three' if n > 2 else 'both'
        body = f'{sheet}<section>{head}\n<ul class="tries">{tries}\n</ul></section>'
    else:
        cls = amount(n)
        body = f'{head}\n<ul class="tries" style="--c:{min(n, 5)}">{tries}\n</ul>'
    return f'<article class="view" id="work-{k}">\n<div class="work {cls}">{body}</div>\n</article>'


def anchor(tab):
    """Where a tab leads when the page's script does not run."""
    return f'<noscript><a class="here-is" id="{tab}"></a></noscript>'


def member(name, role, photo=''):
    """One of the teaching staff: a portrait, or the initials as long as there is none."""
    face = f'<i aria-hidden="true">{name[0]}{name.split()[-1][0]}</i>'
    if photo:
        face = f'<img src="{photo}" width="192" height="192" alt="">'
    return f'\n<li>{face}<b>{e(name)}</b> <span>{e(role)}</span></li>'


def page(teams, name):
    c = COURSE
    stops = c['stops']
    read = [s for s in LECTURES if 'reading' in s]
    what = f'{c["title"]} at {c["school"]}, {c["term"]}: the semester on one line. {len(LECTURES)} interactive lectures, their readings and assignments, and {len(teams)} team projects.'
    staff = member(c['instructor'], 'Instructor', 'instructor.webp').replace(
        f'<b>{e(c["instructor"])}</b>', f'<b><a href="#about">{e(c["instructor"])}</a></b>'
    ) + ''.join(member(n, r, *(f'people/{p}.webp' for p in photo)) for n, r, *photo in c['staff'])
    text = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(c['title'])} · {c['code']}</title>
<meta name="description" content="{e(what)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c['title'])}, {c['code']}">
<meta property="og:description" content="{e(what)}">
<meta property="og:url" content="https://pivezhan.github.io/csc4110/">
<meta property="og:image" content="https://pivezhan.github.io/csc4110/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#00342e">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{fresh('page.css')}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<header class="bar">
<a class="home" href="#home" aria-label="Home" title="Home">{icon('home', 'i')}</a>
<nav class="tabs" aria-label="Main">
<a href="#lectures" data-tab="lectures">Lectures</a>
<a href="#assignments" data-tab="assignments">Assignments</a>
<a href="#readings" data-tab="readings">Readings</a>
<a href="#projects" data-tab="projects">Projects</a>
</nav>
<div class="here" hidden><a class="prev">{icon('prev', 'i')}</a><p><b></b><span></span></p><a class="next">{icon('next', 'i')}</a></div>
<p class="extra"><a href="#ai">{helped()}</a><a href="#about">About</a></p>
</header>
<main class="room">
<section id="semester" data-scene="home" aria-label="The semester">
<div class="intro">
<div><h1>{e(c['title'])}</h1><p class="where">{c['code']}, {e(c['school'])}, {c['term']}</p></div>
<ul class="staff" aria-label="Teaching staff">{staff}
</ul>
</div>
<svg class="lines" aria-hidden="true"><path class="team t0"/><path class="team t1"/><path class="team t2"/><path class="tie"/><path class="string"/><path class="white"/><path class="ring"/></svg>
{anchor('lectures')}
<ol class="places" aria-label="Lectures and project meetings, in order">
{chr(10).join(place(s) for s in stops)}
</ol>
<ol class="shelf" aria-label="Readings, in order">
{chr(10).join(tome(s) for s in read)}
</ol>
{anchor('projects')}
<ol class="teams" aria-label="Team projects">
{chr(10).join(team(t) for t in teams)}
</ol>
<div class="caption"><p class="legend"><b>Click a picture to open its lecture</b><span><i class="mark">{icon('book', 'i')}</i>Reading</span><span><i class="mark work">{icon('work', 'i')}</i>Assignment</span></p>
<div class="say" hidden><b></b><i></i><p><u></u> </p></div></div>
</section>
<div class="views">
{anchor('readings')}
{chr(10).join(reading(s) for s in read)}
{anchor('assignments')}
{chr(10).join(work(s) for s in LECTURES if s.get('exercises'))}
{chr(10).join(overview(t) for t in teams)}
<article class="view" id="about"><div class="note"><img src="instructor.webp" width="400" height="400" alt="{e(c['instructor'])}" loading="lazy">
<div><h2 tabindex="-1">{e(c['instructor'])}</h2>
<p>Assistant Professor (Teaching) of Computer Science at Wayne State University. {out('https://pivezhan.github.io/', 'Home page')}, {out('https://engineering.wayne.edu/profile/hn0770', 'university profile')}.</p>
<p>This is the instructor’s own page, not an official Wayne State University site. The lectures show what was taught in {c['term']}, in the page’s own words and some with new examples; each one names its sources on its slides. The lectures from Version control to Architecture, and Code review, build on the course as Amiangshu Bosu taught it before.</p></div>
<div class="credits"><p>Readings and videos belong to their authors, and the links lead to them. The people in the drawings are not real; where a slide shows a real person, it names them.</p>
<p>Each project is its team’s own work, and the team is responsible for it. Its own name and its repository appear here once the whole team has agreed.</p>
<p>If you use this material, {out('https://github.com/pivezhan/csc4110#cite-this-work', 'please cite it')}. The page’s own texts and drawings are under <a rel="license noopener" target="_blank" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, its code is under the {out('https://github.com/pivezhan/csc4110/blob/main/LICENSE-CODE', 'MIT licence')}.</p>
<p><a href="#ai">The AI models used for this page</a>. {out('https://github.com/pivezhan/csc4110/blob/main/CREDITS.md', 'Every source, photo and font with its licence')}. {out('https://github.com/pivezhan/csc4110', 'How the page is made')}.</p></div></div></article>
<article class="view" id="ai"><div class="note ai"><h2 tabindex="-1">AI-use statement</h2>
<p><a href="#introduction-s16">The course asks for one</a> with all work: which tool, and for what. This is the one for this page.</p>
<dl class="models">
{chr(10).join(f'<div><dt>{e(model)} <small>{e(by)}</small></dt><dd>{e(what)}</dd></div>' for model, by, what in c['ai'])}
</dl>
<p>{e(c['instructor'])} chose the content and taught it. {out('https://github.com/pivezhan/csc4110#ai-use-statement', 'The statement on GitHub')}.</p></div></article>
</div>
<div class="deck" hidden></div>
</main>
<dialog class="magnified" aria-label="The diagram, large"></dialog>
<script src="{fresh('page.js')}" onerror="document.documentElement.classList.remove('js')"></script>
</body>
</html>
"""
    (OUT / name).write_text(text)
    return len(text)


if __name__ == '__main__':
    args = sys.argv[1:]
    only = {int(a) for a in args if a.isdigit()}
    if 'page' not in args:  # first, because the page marks their addresses with their content
        done = [lecture(i) for i, s in enumerate(LECTURES) if not only or s['n'] in only]
        print(f'{len(done)} lectures, {sum(d[1] for d in done)} slides, {sum(d[2] for d in done) / 1e6:.1f} MB')
        if not only or HOST['n'] in only:
            print('game/index.html', game() // 1000, 'kB')
    teams = json.loads((SRC / 'teams.json').read_text())
    print('index.html', page(teams, 'index.html') // 1000, 'kB')
    if '--draft' in args:
        names = json.loads((ROOT / 'drafts' / 'teams.json').read_text())
        print('draft.html', page([{**names.get(t['id'], {}), **t} for t in teams], 'draft.html') // 1000, 'kB')
