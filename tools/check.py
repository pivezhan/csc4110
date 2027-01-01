#!/usr/bin/env python3
"""The unit tests: does the build do its work, is the site whole, and does it keep its rules?
Python's standard library is all they need. Build the site first.

  python3 tools/check.py [-v]
"""

import json
import re
import subprocess
import sys
import unittest
import zlib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS, SRC = ROOT / 'docs', ROOT / 'src'
sys.path.insert(0, str(ROOT / 'tools'))
import build  # noqa: E402

STOPS = build.COURSE['stops']
LECTURES = build.LECTURES
TEAMS = json.loads((SRC / 'teams.json').read_text())
MONTHS = ['September', 'October', 'November', 'December']
VIEWS = {'home', 'lectures', 'assignments', 'readings', 'projects', 'about', 'ai'}


class Page(HTMLParser):
    """The ids, links, pictures and words of one page."""

    def __init__(self, path):
        super().__init__()
        self.path, self.ids, self.links, self.pictures, self.scripts, self.words, self.code = (
            path,
            [],
            [],
            [],
            [],
            [],
            0,
        )
        self.feed(path.read_text())
        self.text = ' '.join(self.words)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.code += tag in ('script', 'style')
        if 'id' in a:
            self.ids.append(a['id'])
        self.links += [a[k] for k in ('href', 'src', 'data-z', 'data-sheet') if a.get(k)]
        self.links += [x.split()[0] for x in a.get('srcset', '').split(',') if x]
        self.words += [
            v for k, v in attrs if v and (k in ('alt', 'title', 'aria-label', 'content') or k[:5] == 'data-')
        ]
        if tag == 'img':
            self.pictures.append(a)
        if tag == 'script' and 'src' in a:
            self.scripts.append(a['src'])

    def handle_endtag(self, tag):
        self.code -= tag in ('script', 'style')

    def handle_data(self, data):
        if not self.code:
            self.words.append(data)


HOME = Page(DOCS / 'index.html')
DECKS = {s['id']: Page(DOCS / 'lectures' / f'{s["deck"]}_interactive.html') for s in LECTURES}
GAME = Page(DOCS / 'game' / 'index.html')


class Build(unittest.TestCase):
    """The functions of build.py, one at a time."""

    def slide(self, inner, title='A title', attrs='#s02 .auto'):
        return build.slides(f'## {title} {{{attrs}}}\n\n```{{=html}}\n{inner}\n```\n')

    def test_slides_of_an_empty_text_are_none(self):
        self.assertEqual(build.slides(''), [])

    def test_slide_keeps_its_name_its_classes_and_its_words(self):
        want = '<section id="s02" class="auto">\n<h2>A title</h2>\n<p>As taught.</p>\n</section>'
        self.assertEqual(self.slide('<p>As taught.</p>'), [want])

    def test_slide_that_cannot_be_read_stops_the_build(self):
        with self.assertRaisesRegex(ValueError, '2 slides have a title, but only 1'):
            build.slides('## One {#s01}\n\n```{=html}\n<p>a</p>\n```\n## Two {#s02}\n\n```{=htm}\n<p>b</p>\n```\n')

    def test_apostrophe_in_a_title_is_a_real_one(self):
        self.assertIn('<h2>Brooks’s law</h2>', self.slide('', "Brooks's law")[0])

    def test_photo_without_a_depth_map_stays_flat(self):
        self.assertNotIn('data-z', self.slide('<img src="img/none.webp">')[0])

    def test_photo_with_a_depth_map_names_it(self):
        z = next((DOCS / 'lectures' / 'img').glob('*.z.webp')).name
        self.assertIn(f'data-z="img/{z}"', self.slide(f'<img src="img/{z.replace(".z", "")}">')[0])

    def test_drawing_with_ids_used_before_gets_its_own(self):
        drawing = '<svg><marker id="head"></marker><path marker-end="url(#head)"/></svg>'
        text = ''.join(f'## T {{#{s}}}\n\n```{{=html}}\n{drawing}\n```\n' for s in ('s01', 's02'))
        first, second = build.slides(text)
        self.assertIn(drawing, first)
        self.assertIn(drawing.replace('head', 's02-1-head'), second)

    def test_exercises_are_counted_in_words(self):
        one, two = ['Trace it', 'Do.'], ['Fix it', 'Do.']
        self.assertEqual([build.count(x) for x in ([], [one], [one, two])], ['', 'Trace it', '2 exercises'])

    def test_exercise_layout_changes_at_four_and_at_seven(self):
        self.assertEqual([build.amount(n) for n in (1, 2, 3, 4, 6, 7)], ['one', 'some', 'some', 'more', 'more', 'many'])

    def test_sheet_of_pictures_knows_its_states(self):
        for s in LECTURES:
            with self.subTest(s['id']):
                self.assertGreater(build.cells(f'pics/{s["id"]}.webp'), s['rest'])

    def test_project_shows_its_repository_only_with_an_address(self):
        parts = ('id', 'title', 'problem', 'does', 'output', 'source', 'by', 'licence_url', 'licence')
        team = dict.fromkeys(parts, 'x')
        self.assertNotIn('Repository', build.overview(team))
        self.assertIn('href="https://github.com/a/b"', build.overview({**team, 'repo': 'https://github.com/a/b'}))

    def test_project_is_called_what_it_is_until_it_has_a_name(self):
        self.assertEqual(build.called({'title': 'Tea & cake finder'}), 'Tea &amp; cake finder')
        self.assertEqual(build.called({'title': 'Cake finder', 'name': 'Cakewalk'}), 'Cakewalk')

    def test_plantuml_address_can_be_read_back(self):
        code = '@startuml\nA -> B\n@enduml'
        abc = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
        bits = ''.join(f'{abc.index(c):06b}' for c in build.plantuml(code).rsplit('/', 1)[1])
        packed = bytes(int(bits[i : i + 8], 2) for i in range(0, len(bits) - 7, 8))
        self.assertEqual(zlib.decompressobj(-15).decompress(packed).decode(), code)

    def test_a_wide_drawing_gets_a_second_arrangement(self):
        step = '<g class="fragment"><rect x="60" y="10" width="20" height="20"/></g>'
        only = '<text class="on-wide" x="9" y="9">a</text><g class="on-phone"><text x="1" y="9">b</text></g>'
        note = 'data-phone="50 60 | 50 0 100 40 > -50 30"'
        wide, phone = build.upright(f'<svg class="fig" {note} viewBox="0 0 100 40">{step}{only}</svg>').splitlines()
        self.assertIn('viewBox="0 0 100 40"', wide)
        self.assertNotIn('on-phone', wide)
        self.assertIn('viewBox="0 0 50 60"', phone)
        self.assertNotIn('on-wide', phone)
        self.assertIn('<g class="fragment"><g transform="translate(-50 30)"><rect', phone)


class Content(unittest.TestCase):
    """The semester: src/course.json and the built pages say the same."""

    def test_there_are_25_lectures_numbered_from_0(self):
        self.assertEqual([s['n'] for s in LECTURES], list(range(25)))

    def test_there_are_4_project_meetings_24_readings_4_handouts_and_51_exercises(self):
        found = [len(STOPS) - len(LECTURES), *(sum(k in s for s in STOPS) for k in ('reading', 'work'))]
        self.assertEqual([*found, sum(len(s.get('exercises', [])) for s in STOPS)], [4, 24, 4, 51])

    def test_stops_are_in_the_order_of_their_dates(self):
        days = [(MONTHS.index(s['dates'].split()[-1]), int(re.match(r'\d+', s['dates'])[0])) for s in STOPS]
        self.assertEqual(days, sorted(days))

    def test_every_exercise_opens_a_slide_that_exists(self):
        for s in LECTURES:
            for slide, name, _ in s['exercises']:
                with self.subTest(f'{s["id"]}: {name}'):
                    self.assertIn(slide, DECKS[s['id']].ids)
                    self.assertTrue((DOCS / 'thumbs' / f'{s["id"]}-{slide}.webp').exists())

    def test_every_reading_says_what_it_is_and_who_wrote_it(self):
        for s in STOPS:
            if 'reading' in s:
                with self.subTest(s['id']):
                    self.assertTrue(all(s['reading'][k] for k in ('title', 'by', 'url')))

    def test_there_are_12_projects_each_with_its_three_texts_and_its_pictures(self):
        self.assertEqual(len(TEAMS), 12)
        for team in TEAMS:
            with self.subTest(team['title']):
                self.assertTrue(all(team[k] for k in ('problem', 'does', 'output', 'alt', 'by', 'licence')))
                self.assertTrue(team.get('repo', 'https://').startswith('https://'))
                for size in ('', '-s', '-t'):
                    self.assertTrue((DOCS / 'projects' / f'{team["id"]}{size}.webp').exists())

    def test_every_lecture_has_a_way_home(self):
        for name, deck in DECKS.items():
            with self.subTest(name):
                self.assertIn('../index.html', deck.links)


class Links(unittest.TestCase):
    """Nothing on the site leads nowhere."""

    def test_own_files_exist(self):
        for page in [HOME, GAME, *DECKS.values()]:
            for link in {re.split('[?#]', x)[0] for x in page.links if not re.match(r'[a-z]+:|#', x)} - {''}:
                with self.subTest(f'{page.path.name}: {link}'):
                    self.assertTrue((page.path.parent / link).exists())

    def test_scripts_styles_and_lectures_have_the_mark_of_their_content(self):
        for page in [HOME, GAME, *DECKS.values()]:
            kinds = ('.css', '.js', '_interactive.html') if page is HOME else ('.css', '.js')
            own = {x for x in page.links if not re.match(r'[a-z]+:|#', x)}
            for link in {x for x in own if re.split('[?#]', x)[0].endswith(kinds)}:
                with self.subTest(f'{page.path.name}: {link}'):
                    self.assertEqual(link, build.fresh(link.split('?')[0], page.path.parent))

    def test_files_named_in_the_styles_exist(self):
        for sheet in (DOCS / 'page.css', DOCS / 'lectures' / 'lib' / 'deck.css', DOCS / 'game' / 'game.css'):
            for link in re.findall(r'url\(["\']?([^)"\']+)', sheet.read_text()):
                if not link.startswith(('data:', '#')):
                    with self.subTest(f'{sheet.name}: {link}'):
                        self.assertTrue((sheet.parent / link).exists())

    def test_places_on_the_page_exist(self):
        stops = {s['id'] for s in STOPS}
        slides = {f'{name}-{i}' for name, deck in DECKS.items() for i in deck.ids}
        for link in {x[1:] for x in HOME.links if x.startswith('#')}:
            with self.subTest(link):
                self.assertIn(link, VIEWS | stops | slides | set(HOME.ids))

    def test_links_between_lectures_reach_their_slides(self):
        files = {deck.path.name: deck for deck in DECKS.values()}
        for deck in DECKS.values():
            for link in deck.links:
                file, _, slide = link.partition('#')
                if (file in files or not file) and slide:
                    with self.subTest(f'{deck.path.name}: {link}'):
                        self.assertIn(slide, files.get(file, deck).ids)

    def test_drawings_point_only_into_their_own_slide(self):
        for deck in DECKS.values():
            for slide in re.split(r'(?=<section id=)', deck.path.read_text())[1:]:
                with self.subTest(f'{deck.path.name} {slide[13:16]}'):
                    self.assertEqual(
                        {i for i in re.findall(r'url\(#([^)]+)\)', slide) if f'id="{i}"' not in slide}, set()
                    )

    def test_ids_are_unique(self):
        for page in [HOME, GAME, *DECKS.values()]:
            with self.subTest(page.path.name):
                self.assertEqual(len(page.ids), len(set(page.ids)))


class Game(unittest.TestCase):
    """The board game on a page of its own, for a link that somebody shares."""

    def setUp(self):
        self.text, self.deck = GAME.path.read_text(), DECKS[build.HOST['id']].path.read_text()

    def test_it_plays_the_boards_of_the_lecture(self):
        for part in (r'<g class="cell"[^>]*>', r'data-(?:start|turn|money|tosses)="[^"]*"', r'<g class="luck[^>]*>'):
            with self.subTest(part):
                found = re.findall(part, self.text)
                self.assertEqual(found, re.findall(part, self.deck))
                self.assertTrue(found)

    def test_it_says_every_rule_once_in_the_words_of_the_lecture(self):
        listed = re.findall(r'<li><b>(N?FR\d+) [^<]+:</b> (.+)</li>', self.text)
        rules = re.findall(r'data-no="[1-9]\d*" data-says="([^"]+)"', self.deck)
        self.assertEqual([name for name, _ in listed], [f'FR{n}' for n in range(1, 11)] + ['NFR1', 'NFR2', 'NFR3'])
        self.assertEqual([says for _, says in listed[:10]], rules)
        for name, says in listed[10:]:
            with self.subTest(name):
                self.assertIn(f'</b> {says}</li>', self.deck)

    def test_it_stands_alone(self):
        links = re.findall(r'<a ([^>]*\bhref=[^>]*)>', self.text)
        self.assertIn(f'href="{build.SITE}" target="_blank" rel="noopener"', links)
        for link in links:
            with self.subTest(link):
                self.assertRegex(link, r'^href="https://[^"]+" target="_blank" rel="noopener"$')

    def test_a_shared_link_shows_its_picture_and_can_play_in_the_post(self):
        meta = dict(re.findall(r'<meta (?:property|name)="((?:og|twitter):[^"]+)" content="([^"]*)">', self.text))
        own = f'{build.SITE}game/'
        self.assertEqual([meta[x] for x in ('twitter:card', 'twitter:player', 'og:url')], ['player', own, own])
        sides = [int(meta[f'twitter:player:{x}']) for x in ('width', 'height')]
        for name, size in (('og:image', (1200, 630)), ('twitter:image', tuple(2 * x for x in sides))):
            with self.subTest(name):
                self.assertEqual(meta[name][: len(own)], own)
                picture = (DOCS / 'game' / meta[name][len(own) :]).read_bytes()
                self.assertIn(b'\xff\xc0\x00\x11\x08' + b''.join(x.to_bytes(2, 'big') for x in size[::-1]), picture)
                self.assertTrue(meta[f'{name}:alt'])
        self.assertLessEqual(len(meta['twitter:title']), 70)
        self.assertLessEqual(len(meta['twitter:description']), 200)

    def test_it_stays_light(self):
        own = {x.split('?')[0] for x in GAME.links if not re.match(r'[a-z]+:|#', x)}
        fonts = [DOCS / 'fonts' / 'nunito.woff2', *(DOCS / 'lectures' / 'lib').glob('lecture-sans-*.woff2')]
        files = [GAME.path, *(GAME.path.parent / x for x in own), *fonts]
        self.assertLess(sum(f.stat().st_size for f in files), 700_000)


class Rules(unittest.TestCase):
    """What the page must never do."""

    def test_page_says_nothing_about_marks(self):
        marks = r'(?i)\b(?:quiz\w*|midterm|exams?|examination|grad(?:e|es|ed|ing)|rubric|canvas)\b'
        self.assertEqual(re.findall(marks, f'{HOME.text} {GAME.text}'), [])

    def test_lectures_carry_no_quiz_hints(self):
        for name, deck in DECKS.items():
            if name != 'introduction':  # the first lecture explains how the course works
                with self.subTest(name):
                    self.assertEqual(re.findall(r'(?i)\bquiz\w*(?! app)', deck.text), [])

    def test_a_line_of_several_colours_has_no_fixed_length(self):  # Safari gives it to every part of the line
        for path in (SRC / 'lectures').glob('*.qmd'):
            with self.subTest(path.name):
                found = re.findall(r'<text\b[^>]*\stextLength=[^>]*>[^<]*<tspan', path.read_text())
                self.assertEqual(found, [])

    def test_every_drawing_can_be_read_on_a_phone(self):  # there it is 362 pixels wide
        for path in (SRC / 'lectures').glob('*.qmd'):
            text = path.read_text()
            for a, b in build.drawings(text):
                drawing = re.sub(r'<svg class="who.*?</svg>', '', text[a:b], flags=re.S)  # a portrait may hold initials
                width = re.search(r'^<svg class="fig[^>]*\sviewBox="0 0 ([\d.]+) ', drawing)
                words = [float(x) for x in re.findall(r'<text\b[^>]*\sfont-size="([\d.]+)', drawing)]
                if width and words and 'class="pan"' not in text[a - 120 : a] and 'data-phone=' not in drawing[:200]:
                    with self.subTest(path.name, drawing=drawing[:90]):
                        self.assertGreaterEqual(min(words) * 362 / float(width[1]), 8.9)

    def test_nothing_gives_a_mail_address(self):
        sources = [*SRC.rglob('*.json'), *SRC.rglob('*.qmd')]
        for path in [HOME.path, GAME.path, *(deck.path for deck in DECKS.values()), *sources]:
            with self.subTest(path.name):
                found = re.findall(r'[\w.+-]+@(?!example\.com)[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b', path.read_text())
                self.assertEqual([a for a in found if a != 'git@github.com'], [])

    def test_photos_of_others_are_credited(self):
        shown = {x for deck in DECKS.values() for x in deck.links if '//commons.wikimedia.org/wiki/File:' in x}
        credits = (ROOT / 'CREDITS.md').read_text()
        listed = re.findall(
            r'\((https://(?:commons\.wikimedia\.org/wiki/File:|wordpress\.org/photos/)[^)]+)\)', credits
        )
        self.assertEqual(
            {unquote(x) for x in shown} | {unquote(t['source']) for t in TEAMS}, {unquote(x) for x in listed}
        )
        for team in TEAMS:
            with self.subTest(team['title']):
                self.assertIn(f'| {team["by"]} | [{team["licence"]}]({team["licence_url"]}) |', credits)

    def test_lectures_name_on_their_first_slide_what_they_build_on(self):
        bosu = "based on Amiangshu Bosu's course at Wayne State University"
        names = dict.fromkeys((1, 2, 3, 4, 5, 6, 17), bosu) | {21: 'Rajlich', 22: 'Rajlich', 24: 'Highline College'}
        for n, name in names.items():
            with self.subTest(f'Lecture {n}'):
                lecture = next((SRC / 'lectures').glob(f'Lecture_{n:02}_*.qmd')).read_text()
                self.assertIn(name, lecture.split('\n## ')[1])
        self.assertIn(f'Lecture 2 is {bosu}', GAME.text)

    def test_every_ai_model_is_named_on_the_page_and_on_github(self):
        texts = {name: (ROOT / name).read_text() for name in ('README.md', 'CREDITS.md')}
        for model in [m[0] for m in build.COURSE['ai']] + ['GPT-6.1 Terra']:
            for name, text in {**texts, 'the page': HOME.text}.items():
                with self.subTest(f'{model}: {name}'):
                    self.assertIn(model, ' '.join(text.split()))
        self.assertIn(build.helped(), GAME.text)
        self.assertIn(f'{build.SITE}#ai', GAME.links)
        for name, deck in DECKS.items():
            with self.subTest(name):
                self.assertIn(build.helped(), deck.path.read_text().split('</section>')[0])
                self.assertIn('../index.html#ai', deck.links)

    def test_the_citation_is_the_same_everywhere_and_the_page_asks_for_it(self):
        texts = {name: (ROOT / name).read_text() for name in ('README.md', 'CITATION.cff')}
        for name, text in texts.items():
            for part in (
                'If you use this material, please cite it',
                'Pivezhandi',
                f'{build.COURSE["title"]} ({build.COURSE["code"]}): Interactive Lectures',
                build.COURSE['term'].split()[-1],
                'https://pivezhan.github.io/csc4110/',
            ):
                with self.subTest(f'{name}: {part}'):
                    self.assertIn(part, text)
        self.assertIn('\n## Cite this work\n', texts['README.md'])
        for page in (HOME, GAME):
            self.assertIn('https://github.com/pivezhan/csc4110#cite-this-work', page.links)

    def test_the_licences_are_named_everywhere_with_what_they_leave_out(self):
        deed = 'https://creativecommons.org/licenses/by/4.0/'
        self.assertTrue((ROOT / 'LICENSE').read_text().startswith('Attribution 4.0 International\n'))
        self.assertIn('\nlicense: CC-BY-4.0\n', (ROOT / 'CITATION.cff').read_text())
        code = (ROOT / 'LICENSE-CODE').read_text()
        self.assertTrue(code.startswith('MIT License\n'))
        for part in ('Mohammad Pivezhandi', 'Interactive Lectures', 'https://pivezhan.github.io/csc4110/'):
            with self.subTest(f'the copyright line: {part}'):
                self.assertIn(part, code.split('\n\n')[1])
        for part in ('[CC BY 4.0](LICENSE)', '[MIT licence](LICENSE-CODE)'):
            with self.subTest(f'CREDITS.md: {part}'):
                self.assertIn(part, (ROOT / 'CREDITS.md').read_text())
        self.assertIn(deed, HOME.links)
        self.assertIn(deed, GAME.links)
        self.assertIn('https://github.com/pivezhan/csc4110/blob/main/LICENSE-CODE', HOME.links)
        rights = (ROOT / 'README.md').read_text().split('\n## Rights\n')[1]
        for part in (
            deed,
            '(LICENSE)',
            '(LICENSE-CODE)',
            '(CREDITS.md)',
            '(#cite-this-work)',
            'portraits',
            'team projects',
            'The code',
        ):
            with self.subTest(part):
                self.assertIn(part, rights)

    def test_fonts_come_with_their_licence(self):
        licence = (DOCS / 'fonts' / 'OFL.txt').read_text()
        for font in DOCS.rglob('*.woff2'):
            with self.subTest(font.name):
                self.assertIn('lecture-sans-*' if font.name.startswith('lecture-sans-') else font.name, licence)

    def test_there_is_no_logo(self):
        self.assertEqual([f.name for f in DOCS.rglob('*logo*')], [])

    def test_pictures_are_described_or_marked_as_decoration(self):
        for page in [HOME, GAME, *DECKS.values()]:
            with self.subTest(page.path.name):
                self.assertEqual([p.get('src') for p in page.pictures if 'alt' not in p], [])

    def test_site_runs_only_its_own_scripts(self):
        for page in [HOME, GAME, *DECKS.values()]:
            with self.subTest(page.path.name):
                self.assertEqual([s for s in page.scripts if '//' in s], [])

    def test_first_view_stays_light(self):
        first = ['index.html', 'page.css', 'page.js', 'fonts/nunito.woff2', 'class.webp']
        first += [f'pics/{s["id"]}-s.webp' for s in STOPS]
        self.assertLess(sum((DOCS / f).stat().st_size for f in first), 1_000_000)

    def test_a_team_is_named_only_when_every_member_agreed(self):
        for team in TEAMS:
            with self.subTest(team['title']):
                if 'name' in team or 'repo' in team:
                    self.assertRegex(team.get('agreed', ''), r'^\d{4}-\d\d-\d\d$')

    def test_names_that_wait_for_their_team_are_nowhere(self):
        drafts = ROOT / 'drafts' / 'teams.json'
        if not drafts.exists():
            self.skipTest('the names are only on the computer of the owner')
        waiting = {t['id'] for t in TEAMS if 'agreed' not in t}
        names = [t['name'] for k, t in json.loads(drafts.read_text()).items() if k in waiting]
        texts = [f for f in ROOT.rglob('*') if f.suffix in {'.html', '.js', '.css', '.json', '.md', '.qmd', '.py'}]
        for file in texts:
            if 'draft' not in str(file.relative_to(ROOT)):
                self.assertEqual([n for n in names if n in file.read_text()], [], file.name)

    def test_drafts_and_secrets_are_not_in_git(self):
        run = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True)
        if run.returncode:
            self.skipTest('not a git clone')
        files = run.stdout.split()
        self.assertEqual([f for f in files if re.search(r'(^|/)draft|\.env|\.pem$|\.DS_Store', f)], [])
        secret = re.compile(
            rb'gh[pousr]_\w{30}|github_pat_\w{30}|AKIA[A-Z0-9]{16}|BEGIN [A-Z ]*PRIVATE KEY|\bsk-[\w-]{30}'
        )
        self.assertEqual([f for f in files if secret.search((ROOT / f).read_bytes())], [])


if __name__ == '__main__':
    unittest.main()
