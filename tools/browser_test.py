#!/usr/bin/env python3
"""The browser tests: open the built site and use it like a visitor.

  python3 tools/browser_test.py                      every part, in Chromium
  python3 tools/browser_test.py webkit               every part, in another browser
  python3 tools/browser_test.py chromium keys touch  only these parts
  python3 tools/browser_test.py --draft              the draft page, with the name of every team

Needs Playwright:  pip install -r requirements-dev.txt && python3 -m playwright install chromium webkit firefox
"""

import contextlib
import functools
import hashlib
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from playwright.sync_api import TimeoutError as TooLate
from playwright.sync_api import sync_playwright
from serve import DOCS, serve

AXE = 'https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js'
AXE_SHA256 = 'b511cd9dec01c76f4b2ad1723b66b6db37d4c2eb4ed199076e1829d9ee7b75e3'
SCREENS = [
    (1920, 1080),
    (1440, 789),
    (1366, 625),
    (1280, 720),
    (1024, 768),
    (1024, 600),
    (1024, 1366),
    (834, 1112),
    (768, 1024),
    (720, 789),
    (390, 844),
    (390, 664),
    (360, 640),
    (320, 568),
    (844, 342),
    (667, 375),
    (740, 320),
]
LOOK = """() => {
  const W = innerWidth, H = innerHeight, found = [], view = document.querySelector('.view.on');
  const cards = W > 760 && H > 520; // smaller windows may scroll a reading, but never lose a part of it
  const page = document.scrollingElement;
  if (page.scrollHeight > H + 1 || page.scrollWidth > W + 1) found.push('the page scrolls');
  if (view?.closest('.waiting')) found.push('its words do not show');
  const seen = e => {
    for (let q = e; q; q = q.parentElement) {
      const s = getComputedStyle(q);
      if (+s.opacity < .1 || s.visibility === 'hidden' || s.display === 'none') return false;
    }
    return true;
  };
  const place = e => {
    const words = document.createRange();
    words.selectNodeContents(e);
    return (e.matches('h2, h3') ? e : words).getBoundingClientRect();
  };
  const name = e => `"${e.textContent.trim().slice(0, 20)}"`;
  const words = '.bar a, .bar b, .intro h1, .intro li, .name span, .name small, .month, .caption b, .caption p, .tome b';
  for (const e of document.querySelectorAll(words)) {
    if (!e.textContent.trim() || e.closest('.sr, .front') || !seen(e)) continue;
    const r = place(e);
    if (r.width && (r.left < -1 || r.right > W + 1 || r.top < -1 || r.bottom > H + 1)) found.push(`${name(e)} is cut off`);
  }
  const here = document.querySelector('.here:not([hidden]) p');
  if (here) {
    const r = place(here), title = here.querySelector('b');
    if (title.scrollWidth > title.clientWidth + 1) found.push('the name in the bar ends in dots');
    for (const e of document.querySelectorAll('.bar a[href]')) {
      const q = e.getBoundingClientRect();
      if (q.right > r.left + 1 && q.left < r.right - 1 && q.bottom > r.top + 4 && q.top < r.bottom - 4) found.push(`the name in the bar lies on ${e.className || name(e)}`);
    }
  }
  if (document.querySelector('#semester').dataset.scene === 'readings')
    for (const e of document.querySelectorAll('.tome.plain')) found.push(`${name(e)} has no title`);
  const side = document.querySelector('.covers') ? '.front' : '.spine';
  for (const e of document.querySelectorAll(`${side} > :is(b, span)`)) {
    const book = e.parentElement.getBoundingClientRect(), r = place(e);
    if (seen(e) && (r.left < book.left - 3 || r.right > book.right + 3 || r.top < book.top - 3 || r.bottom > book.bottom + 3))
      found.push(`${name(e)} is larger than its book`);
  }
  for (const e of view?.querySelectorAll('h2, h3, p, li, dt, dd, a, b, span, button') || []) {
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()), box = e.getBoundingClientRect();
    if (!own || box.width < 3 || !seen(e)) continue;
    let r = place(e);
    for (let q = e.parentElement; q; q = q.parentElement) {
      const how = getComputedStyle(q).overflowY, b = q.getBoundingClientRect();
      if (/auto|scroll/.test(how) && q.scrollHeight > q.clientHeight + 1) r = b; // whoever scrolls it sees it
      else if (how !== 'visible' && (r.top < b.top - 6 || r.bottom > b.bottom + 6 || r.right > b.right + 1)) {
        found.push(`${name(e)} is lost`);
        break;
      }
    }
    if (r.left < -1 || r.right > W + 1 || r.top < -4 || r.bottom > H + 4) found.push(`${name(e)} is outside`);
  }
  for (const e of view?.querySelectorAll('.leaf, .sheet, .part:not([hidden]), .note, .brief') || [])
    if ((cards || e.matches('.brief')) && e.scrollHeight > e.clientHeight + 2) found.push(`${e.className} scrolls`);
  const text = view?.querySelector('.brief')?.getBoundingClientRect();
  if (text) {
    const big = document.querySelector('.team.large .pic').getBoundingClientRect();
    if (big.right > text.left + 1 && big.bottom > text.top + 1) found.push('the picture covers the words');
    if (big.left < -1 || big.top < 40 || big.width < 60)
      found.push(`the picture is ${Math.round(big.width)} px at ${Math.round(big.left)}, ${Math.round(big.top)}`);
  }
  return found.slice(0, 4);
}"""  # what does not fit into the window
LETTERS = """() => [['.name :is(span, small)', 9], ['.tome :is(b, span)', 6.5], ['.tome span', 7.5]].flatMap(([which, least]) =>
  [...document.querySelectorAll(which)].filter(e => {
    const seen = e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getClientRects().length;
    return seen && parseFloat(getComputedStyle(e).fontSize) < least - 0.05;
  }).map(e => `"${e.textContent.trim()}" has ${getComputedStyle(e).fontSize}`)).slice(0, 4)"""  # words that are too small
STEP = """least => { // one step of an assignment: its button beside or above the code, its diagram large enough, no word on a line
  const found = [], part = document.querySelector('.view.on .part:not([hidden])'), one = document.createRange();
  for (const code of part.querySelectorAll('.code')) {
    const pre = code.querySelector('pre'), button = code.querySelector('.copy');
    for (const says of ['Copy', 'Selected'])
      for (const left of [0, 1e4]) {
        button.textContent = says;
        pre.scrollLeft = left;
        const b = button.getBoundingClientRect(), walk = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT);
        let under = '';
        for (let n; (n = walk.nextNode()); )
          for (let i = 0; i < n.length; i++) {
            one.setStart(n, i);
            one.setEnd(n, i + 1);
            const r = one.getBoundingClientRect();
            if (n.data[i].trim() && r.right > b.left && r.left < b.right && r.bottom > b.top + 1 && r.top < b.bottom - 1) under += n.data[i];
          }
        if (under) found.push(`${says} lies on "${under}"`);
        const boxes = [];
        for (let e = button.parentElement; e; e = e.parentElement) boxes.push([e, e.scrollTop, e.scrollLeft]);
        button.scrollIntoView({ block: 'center', behavior: 'instant' }); // as somebody would who wants to click it
        const c = button.getBoundingClientRect(), hits = [[0.5, 0.5], [0.1, 0.3], [0.9, 0.7]].filter(([x, y]) =>
          document.elementFromPoint(c.left + c.width * x, c.top + c.height * y)?.closest('.copy') === button);
        if (hits.length < 3) found.push(`a click on ${says} does not reach it`);
        for (const [e, top, side] of boxes) if (e !== pre) [e.scrollTop, e.scrollLeft] = [top, side];
      }
    button.textContent = 'Copy';
    pre.scrollLeft = 0;
  }
  if (part.querySelector('.drawn') && !part.querySelector('.draw svg')) found.push('its diagram has not the font of the page');
  for (const svg of part.querySelectorAll('.draw svg')) {
    const k = svg.getBoundingClientRect().width / svg.viewBox.baseVal.width, words = [...svg.querySelectorAll('text')];
    const small = k * Math.min(...words.map(e => parseFloat(getComputedStyle(e).fontSize)));
    if (small < least - 0.05) found.push(`the words of its diagram are ${small.toFixed(1)} px high`);
    const boxes = words.map(e => [e.textContent, e.getBBox()]);
    for (const e of svg.querySelectorAll('rect, line, path, polyline, polygon, circle, ellipse'))
      for (let at = 0; at <= e.getTotalLength(); at++) {
        const p = e.getPointAtLength(at), hit = boxes.find(([, b]) => p.x > b.x - 1 && p.x < b.x + b.width + 1 && p.y > b.y + b.height * 0.2 && p.y < b.y + b.height * 0.84);
        if (hit) {
          found.push(`a line of its diagram touches "${hit[0]}"`);
          break;
        }
      }
  }
  return found.slice(0, 4);
}"""
LINES = """const lines = (e, but) => { // its lines of text, without the space above and below the letters
    const out = [], words = document.createRange(), walk = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      if (!walk.currentNode.data.trim() || but?.contains(walk.currentNode)) continue;
      words.selectNodeContents(walk.currentNode);
      for (const r of words.getClientRects())
        if (r.width > 2) out.push([r.left, r.top + r.height * .2, r.right, r.bottom - r.height * .12]);
    }
    return out;
  };"""
CLEAR = """const clear = e => { // how much of it can be seen, from 0 to 1
    let shown = 1;
    for (let q = e; q; q = q.parentElement) {
      const s = getComputedStyle(q);
      if (s.visibility === 'hidden' || s.display === 'none') return 0;
      shown *= s.opacity;
    }
    return shown;
  };"""
COVERED = (
    """() => {
  const $$ = q => [...document.querySelectorAll(q)], whose = e => e.closest('[data-id]')?.dataset.id;
  """
    + LINES
    + CLEAR
    + """
  const seen = e => clear(e) > .12;
  const level = e => !/rotate\\((?!0deg)/.test(e.style.transform); // below the shelf the names are slanted: their boxes meet, their letters do not
  const ring = e => { // how far the rings around a picture reach, that of the focus included
    const s = getComputedStyle(e), outline = s.outlineStyle === 'none' ? 0 : parseFloat(s.outlineWidth) + parseFloat(s.outlineOffset);
    return Math.max(0, outline, ...[...s.boxShadow.matchAll(/0px 0px 0px ([\\d.]+)px/g)].map(m => +m[1]));
  };
  const name = e => `${e.className.split(' ').pop()} of ${whose(e) || 'the page'}`;
  const covered = window.covered = { frames: 0, found: new Set() };
  const look = () => {
    covered.frames++;
    const over = $$('.place :is(.pic, .mark), .snake .month').filter(seen).map(e => {
      const r = e.getBoundingClientRect(), round = !e.matches('.month');
      return [e, r, round && r.width / 2 + ring(e) * r.width / e.offsetWidth, r.x + r.width / 2, r.y + r.height / 2];
    }).filter(([, r]) => r.width > 1);
    const words = '.place :is(.name, .month), .caption :is(b, p, i), .intro :is(h1, p, li), .extra a, .view .brief :is(h2, dt, dd, p)';
    const all = [];
    for (const e of $$(words).filter(seen))
      for (const [l, t, r, b] of lines(e)) {
        if (clear(e) > .5 && level(e)) {
          for (const [f, L, T, R, B] of all)
            if (!f.contains(e) && !e.contains(f) && Math.min(r - L, R - l, b - T, B - t) > 3 && (whose(e) !== whose(f) || !whose(e)))
              covered.found.add(`"${e.textContent.trim().slice(0, 20)}" on the words "${f.textContent.trim().slice(0, 20)}"`);
          all.push([e, l, t, r, b]);
        }
        for (const [c, box, far, x, y] of over) {
          if (whose(c) === whose(e) && (c.matches('.month') || e.matches('.month'))) continue; // a month stands on its own picture
          const deep = far
            ? far - Math.hypot(Math.max(l - x, 0, x - r), Math.max(t - y, 0, y - b))
            : Math.min(r - box.left, box.right - l, b - box.top, box.bottom - t);
          if (deep > 1) covered.found.add(`${name(c)} on "${e.textContent.trim().slice(0, 20)}" of ${whose(e) || 'the page'}`);
        }
      }
    const side = document.querySelector('.covers') ? '.front' : '.spine, .tome[style*="rotateY(-"] .front';
    for (const e of $$('.tome :is(b, span)').filter(e => e.parentElement.matches(side) && seen(e)))
      for (const [l, t, r, b] of lines(e))
        for (const x of [l + 2, (l + r) / 2, r - 2]) {
          const top = document.elementFromPoint(x, (t + b) / 2)?.closest('.tome');
          if (e.parentElement.getBoundingClientRect().width > 12 && top && top !== e.closest('.tome'))
            covered.found.add(`${top.getAttribute('aria-label').slice(0, 20)} on the book "${e.textContent.slice(0, 20)}"`);
        }
    requestAnimationFrame(look);
  };
  look();
}"""
)  # whether something lies on a word, in every drawn frame
ABOVE = (
    """() => {
  const style = document.createElement('style');
  style.textContent = '.measure, .measure * { pointer-events: auto !important }'; // so that the browser names every layer
  document.head.append(style);
  const above = window.above = { frames: 0, steps: 0, found: new Set() }, range = document.createRange();
  addEventListener('hashchange', () => above.steps++); // after the page itself has dealt with it
  const PICTURE = '.pic, .mark, .month, .tome, .spine, .front, .deck, img, canvas, .lines path';
  """
    + CLEAR
    + """
  const look = () => {
    above.frames++;
    document.documentElement.classList.add('measure');
    const known = new Map(), sight = e => known.get(e) ?? known.set(e, clear(e)).get(e);
    const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      const e = walk.currentNode.parentElement, cover = e.closest('.front');
      if (!walk.currentNode.data.trim() || e.closest('script, style, title, noscript, .sr') || sight(e) < .12) continue;
      if (cover && !cover.closest('.covers') && cover.getBoundingClientRect().width < 14) continue; // edge on, nobody sees it
      range.selectNodeContents(walk.currentNode);
      for (const r of range.getClientRects()) {
        if (r.width < 3 || r.height < 3) continue;
        const y = r.top + r.height * .55;
        for (const x of [r.left + 2, r.left + r.width * .27, r.left + r.width / 2, r.left + r.width * .73, r.right - 2])
          for (const top of document.elementsFromPoint(x, y)) { // from the uppermost layer down to the word
            if (top === e || top.contains(e) || e.contains(top)) break;
            const p = top.closest(PICTURE), disc = top.closest('.pic, .mark');
            if (!p || p.contains(e) || sight(p) < .12) continue;
            const line = p.matches('path') && getComputedStyle(p);
            if (line && (line.stroke === 'none' || sight(p) * line.strokeOpacity < .12)) continue; // a line nobody sees
            if (p.closest('.tome') && p.closest('.tome') === e.closest('.tome')) continue; // its own cover
            if (disc) { // its box has corners, the picture is round
              const c = disc.getBoundingClientRect();
              if (Math.hypot(x - c.x - c.width / 2, y - c.y - c.height / 2) > c.width / 2) continue;
            }
            above.found.add(`${p.className.baseVal ?? p.className ?? ''} ${p.localName} on "${walk.currentNode.data.trim().slice(0, 20)}"`);
            break;
          }
      }
    }
    document.documentElement.classList.remove('measure');
    const side = document.querySelector('.covers') ? '.front' : '.spine';
    for (const b of document.querySelectorAll('.shelf li'))
      if (b.style.opacity > .9 && clear(b) > .9 && clear(b.querySelector(side)) < .9) above.found.add('a whole book has gone');
  };
  const painted = new MessageChannel(), next = () => { painted.port2.postMessage(0); requestAnimationFrame(next); };
  painted.port1.onmessage = look;
  requestAnimationFrame(next);
}"""
)  # the same, asked of the browser itself after every painted frame: is any picture, or a lecture, above any word?
MISSING = (
    """() => {
  const $ = q => document.querySelector(q), out = [], deck = $('.deck'), kind = $('#semester').dataset.scene, W = innerWidth, H = innerHeight;
  """
    + CLEAR
    + """
  if (!deck.hidden) {
    const slides = deck.querySelectorAll('iframe'), box = slides[0]?.getBoundingClientRect();
    if (slides.length !== 1 || clear(slides[0]) < .99) return ['the lecture is not there'];
    if (box.left > 0 || box.right < W || box.bottom < H || Math.abs(box.top - $('.bar').getBoundingClientRect().bottom) > 1) out.push('it leaves a part of the window free');
    if (clear(deck.querySelector('img')) > .01) out.push('its picture is still behind it');
    return out;
  }
  const list = q => [...document.querySelectorAll(q)], count = (what, all, there) => all.length === there.length || out.push(`${there.length} of ${all.length} ${what}`);
  const pictures = list('.place').filter(p => clear(p) > .9 && p.querySelector('.pic').getBoundingClientRect().width > 8);
  if (['home', 'lectures', 'assignments', 'projects'].includes(kind) && H > 520) count('names', pictures, pictures.filter(p => clear(p.querySelector('.name')) > .9));
  if (kind === 'readings') count('titles', list('.tome'), list('.tome').filter(b => b.matches('.plain') || clear(b.querySelector($('.covers') ? '.front b' : '.spine b')) > .9));
  if (['home', 'lectures', 'assignments', 'readings', 'projects'].includes(kind)) { if (clear($('.caption')) < .9) out.push('no words below'); }
  else if (!$('.view.on') || clear($('.view.on h2')) < .99) out.push('the open page is not there');
  if (kind === 'home' && clear($('.intro')) < .9) out.push('no heading');
  return out;
}"""
)  # which words a visitor should see when all has come to rest, and does not
WAYS = (
    '@patterns home',
    'lectures @uml lectures security home',
    'assignments @patterns patterns-s05 assignments home',
    'readings @scrum read-uml uml read-uml readings home',
    'projects @project project projects lectures projects home',
    'about ai home uml scrum work-scrum scrum read-scrum home',
    'readings! assignments! uml! home! readings! projects! readings! home < < <',
)  # through the page: an address, @ a picture that is clicked, < back; after ! the next step comes at once
SPOT = """id => {
  const [picture, book] = [`.place[data-id="${id}"] .pic`, `.shelf li[data-id="${id}"] .tome`].map(q => document.querySelector(q));
  const r = (book?.checkVisibility({ visibilityProperty: true }) ? book : picture).getBoundingClientRect();
  return [r.x + r.width / 2, r.y + r.height / 2];
}"""  # where the picture of a place is, or its book when the books are shown
FIGURE = (
    """i => {
  """
    + LINES
    + """
  const slide = document.querySelector('.present'), who = slide.querySelectorAll('.who')[i], m = who.parentNode.getScreenCTM();
  const [x, y, w, h] = ['x', 'y', 'width', 'height'].map(k => +who.getAttribute(k));
  const spot = (a, b) => [m.a * (x + w * a) + m.c * (y + h * b) + m.e, m.b * (x + w * a) + m.d * (y + h * b) + m.f];
  const back = m.inverse(), hidden = [];
  for (const [l, t, r, b] of lines(slide, who))
    for (let at = l + 1; at < r; at += 3) {
      const [u, v] = [back.a * at + back.c * (t + b) / 2 + back.e, back.b * at + back.d * (t + b) / 2 + back.f];
      const [a, c] = [(u - x) / w, (v - y) / h]; // where the letter is in the figure's box, whose upper corners are empty
      if (a > 0 && a < 1 && c > 0 && c < 1 && (c > .75 || Math.abs(a - .5) < .42))
        if (document.elementFromPoint(at, (t + b) / 2)?.closest('.who') === who) hidden.push(Math.round(at));
    }
  return { hidden: hidden.length, wide: w, at: spot(.5, .6), thing: who.classList.contains('thing') };
}"""
)  # how many letters are under a person in a slide, and where that person is

BESIDE = """gap => { // free ground around an open page: as far left, right, up and down as there is some, so far from all else
  const free = (x, y) => [-gap, 0, gap].every(a => [-gap, 0, gap].every(b => {
    const e = document.elementFromPoint(x + a, y + b);
    return e?.closest('.room') && !e.closest('.open, .sheet, .note, .brief, h2, h3, a, button');
  }));
  const found = [];
  for (let y = 60; y < innerHeight - gap; y += gap + 1)
    for (let x = gap + 1; x < innerWidth - gap; x += gap + 1) if (free(x, y)) found.push([x, y]);
  const most = how => found.reduce((a, b) => (how(b) > how(a) ? b : a));
  return found.length ? [p => -p[0], p => p[0], p => -p[1], p => p[1]].map(most) : [];
}"""
ON = """finger => { // points on an open page that are no link: its words, its paper; and, with a mouse, right next to its links
  const found = [], view = document.querySelector('.view.on'), W = innerWidth, H = innerHeight;
  const add = (kind, x, y) => {
    const e = x > 0 && y > 0 && x < W && y < H && document.elementFromPoint(x, y);
    const link = (a, b) => document.elementFromPoint(x + a, y + b)?.closest('a[href], button'); // a phone takes a near miss for the link
    if (e && !link(0, 0) && !(finger && [-18, -12, -6, 0, 6, 12, 18].some(a => [-18, -12, -6, 0, 6, 12, 18].some(b => link(a, b))))) found.push([kind, Math.round(x), Math.round(y)]);
  };
  const walk = document.createTreeWalker(view, NodeFilter.SHOW_TEXT), range = document.createRange();
  while (walk.nextNode()) {
    range.selectNodeContents(walk.currentNode);
    const r = range.getClientRects()[0];
    if (!(r?.width > 3) || !walk.currentNode.data.trim() || !walk.currentNode.parentElement.checkVisibility()) continue;
    const x = r.x + r.width / 2, y = r.y + r.height / 2;
    if (walk.currentNode.parentElement.contains(document.elementFromPoint(x, y))) add('a word', x, y); // the paper may end above it
  }
  for (const e of view.querySelectorAll('.leaf, .sheet, .note')) {
    const r = e.getBoundingClientRect();
    for (const [a, b] of [[.03, .03], [.97, .03], [.5, .5], [.03, .97], [.97, .97]]) add('paper', r.x + r.width * a, r.y + r.height * b);
  }
  for (const e of [...view.querySelectorAll('a[href], button'), ...document.querySelectorAll('.bar a[href]')]) {
    const r = e.getBoundingClientRect();
    if (r.width) for (const [x, y] of [[r.x - 5, r.y + r.height / 2], [r.right + 5, r.y + r.height / 2], [r.x + r.width / 2, r.bottom + 5]]) add('next to a link', x, y);
  }
  return found;
}"""


AIMS = """view => { // what a visitor can go to: every sign, picture and book in sight, where it leads and is; for a sign, its picture, too
  const found = [], middle = r => [r.x + r.width / 2, r.y + r.height / 2], add = (goal, e, on) => {
    const r = e.getBoundingClientRect(), there = e.checkVisibility({ opacityProperty: true, visibilityProperty: true });
    if (there && r.width > 6) found.push([goal, ...middle(r), r.width, on && middle(on.getBoundingClientRect())]);
  };
  if (view === 'readings') for (const b of document.querySelectorAll('.shelf li')) add('#read-' + b.dataset.id, b.querySelector('.tome'));
  else for (const p of document.querySelectorAll('.places .place')) {
    for (const m of p.querySelectorAll('.mark')) add(m.getAttribute('href'), m, p.querySelector('.pic'));
    add(p.matches('.lecture') ? '#' + p.dataset.id : '#projects', p.querySelector('.pic'));
  }
  return found;
}"""
PENCILS = """() => [...document.querySelectorAll('.mark')].flatMap(m => { // how far each drawing is from the middle of its sign
  const [a, b] = [m, m.querySelector('svg')].map(e => e.getBoundingClientRect());
  return a.width > 9 ? [Math.hypot(b.x + b.width / 2 - a.x - a.width / 2, b.y + b.height / 2 - a.y - a.height / 2)] : [];
})"""


class Visitor:
    """Somebody with a browser window."""

    checks, failed = 0, []

    def __init__(self, browser, address, width=1440, height=789, **kind):
        self.address, self.engine = address, browser.browser_type.name
        self.page = browser.new_context(viewport={'width': width, 'height': height}, **kind).new_page()
        self.page.set_default_timeout(15000)
        self.page.on('pageerror', lambda e: self.check('no script error', False, str(e)[:200]))
        self.page.on('console', lambda m: m.type == 'error' and self.check('clean console', False, m.text[:200]))

    def check(self, what, good, more=''):
        Visitor.checks += 1
        if not good:
            Visitor.failed.append(f'{what} {more}')

    def open(self, view=''):
        self.page.goto('about:blank')
        self.page.goto(self.address + (f'#{view}' if view else ''))
        self.wait('document.fonts.status === "loaded"')
        self.page.wait_for_timeout(300)
        self.rest()

    def wait(self, condition, limit=15000):
        try:
            self.page.wait_for_function(condition, timeout=limit)
        except TooLate as e:
            raise AssertionError(f'{self.page.url.rsplit("/", 1)[-1]} waits in vain for {condition}') from e

    def rest(self):
        """Until the page knows the size of its window and everything on the timeline has arrived."""
        self.page.wait_for_timeout(120)
        self.page.evaluate('() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)))')
        self.wait('!document.querySelector(".moving")')

    def hash(self):
        return self.page.evaluate('location.hash')

    def spot(self, stop):
        """Where a stop's picture is, and how large."""
        find = f"document.querySelector(`.place[data-id='{stop}'] .pic`).getBoundingClientRect()"
        return self.page.evaluate(
            f'(() => {{ const r = {find}; return [r.x + r.width / 2, r.y + r.height / 2, r.width]; }})()'
        )

    def hover(self, stop):
        x, y, _ = self.spot(stop)
        self.page.mouse.move(x - 3, y)
        self.page.mouse.move(x, y)
        self.rest()

    def click(self, stop):
        self.hover(stop)
        x, y, _ = self.spot(stop)
        self.page.mouse.click(x, y)

    def tab(self, name):
        self.page.click(f'.tabs [data-tab={name}]')
        self.rest()

    def home(self):
        self.page.click('.bar .home')
        self.wait('document.querySelector(".deck").hidden')
        self.rest()

    def lecture(self):
        """Until a lecture is open."""
        self.wait('document.querySelector(".deck iframe.on") && !document.querySelector(".deck").hidden')
        self.page.wait_for_timeout(500)

    def inside(self, what):
        """Asks the open lecture something."""
        return self.page.frames[-1].evaluate(what)

    def middle(self, what):
        """Where something in the open lecture is, seen from the window, and how wide."""
        x, y, wide = self.inside(
            f'(() => {{ const r = document.querySelector(`{what}`).getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, r.width]; }})()'
        )
        box = self.page.evaluate(
            "(() => { const r = document.querySelector('.deck iframe').getBoundingClientRect(); return [r.x, r.y]; })()"
        )
        return x + box[0], y + box[1], wide

    def swipe(self, x, to, y):
        """A finger moves sideways. Only Chromium lets a test do that."""
        finger = self.page.context.new_cdp_session(self.page)
        send = lambda kind, *at: finger.send('Input.dispatchTouchEvent', {'type': kind, 'touchPoints': list(at)})  # noqa: E731
        send('touchStart', {'x': x, 'y': y})
        for i in range(1, 9):
            send('touchMove', {'x': x + (to - x) * i / 8, 'y': y})
            self.page.wait_for_timeout(16)
        send('touchEnd')
        self.page.wait_for_timeout(400)

    def focus(self):
        """What has the focus: a stop, or the name of the element."""
        return self.page.evaluate(
            "(() => { const e = document.activeElement; return e.closest('[data-id]')?.dataset.id || e.tagName; })()"
        )

    def title(self):
        """Where the bar names the open page."""
        return self.page.evaluate(
            "(() => { const r = document.querySelector('.here p').getBoundingClientRect(); return r.width && [r.x + r.width / 2, r.y + r.height / 2]; })()"
        )

    def beside(self, which=0):
        """Clicks or taps beside the open page."""
        self.page.wait_for_timeout(520)  # until then it may be the second half of a double click
        spots = self.page.evaluate(BESIDE, 12) or [
            self.title() or self.page.evaluate(BESIDE, 6)[0]
        ]  # a long page fills a phone
        x, y = spots[which % len(spots)]
        if self.page.evaluate("matchMedia('(pointer: coarse)').matches || navigator.maxTouchPoints > 0"):
            self.page.touchscreen.tap(x, y)
        else:
            self.page.mouse.click(x, y)
        self.page.wait_for_timeout(120)
        self.rest()

    def at(self, what, address):
        self.check(what, self.hash() == address, f'is at {self.hash()}, not {address}')

    def caption(self):
        return self.page.inner_text('.say b') if self.page.is_visible('.say') else ''


def flow(new):
    """From the timeline into a lecture, its reading, its assignment, and always back home."""
    v = new()
    v.open()
    for stop in ('testing', 'introduction', 'responsibility'):
        v.click(stop)
        v.lecture()
        v.at(f'a click opens {stop}', f'#{stop}')
        v.check('its title is in the bar', v.page.inner_text('.here b') != '')
        v.check('one lecture at a time', v.page.locator('.deck iframe').count() == 1)
        v.home()
        v.at('Home leads back', '#home')
    v.open('testing')
    v.lecture()
    player = v.page.frames[-1]
    v.check('no second bar', player.evaluate("getComputedStyle(document.querySelector('.top')).display") == 'none')
    for _ in range(12):
        v.page.keyboard.press('ArrowRight')
        v.page.wait_for_timeout(120)
        if v.hash().endswith('-s02'):
            break
    v.at('the slide is in the address', '#testing-s02')
    v.tab('readings')
    v.at('Readings opens the reading of this lecture', '#read-testing')
    v.tab('assignments')
    v.at('Assignments opens its exercise', '#work-testing')
    v.page.click('#work-testing .try')
    v.lecture()
    v.check('the exercise opens its slide', v.hash().startswith('#testing-s'), v.hash())
    v.tab('lectures')
    v.at('a second click on the tab shows all lectures', '#lectures')
    v.page.go_back()
    v.lecture()
    v.check('Back returns to the slide', v.hash().startswith('#testing-s'), v.hash())
    v.page.go_back()
    v.page.wait_for_timeout(500)
    v.at('Back again returns to the exercise', '#work-testing')
    v.page.click('.here .next')
    v.page.wait_for_timeout(300)
    v.at('the arrow leads to the next assignment', '#work-inputs')
    v.open('patterns')
    v.lecture()
    v.page.keyboard.press('End')
    v.page.wait_for_timeout(200)
    v.inside("document.querySelector('.marks button:last-child').click()")
    v.page.frames[-1].click('.next')
    v.page.wait_for_timeout(900)
    v.at('the last slide leads to the next lecture', '#solid')
    v.lecture()
    v.page.evaluate("""() => {
        const source = document.querySelector('.deck iframe').contentWindow;
        location.hash = 'home';
        dispatchEvent(new MessageEvent('message', { data: { csc4110: true, at: 3, slide: 's03' }, source }));
    }""")
    v.page.wait_for_timeout(900)
    v.at('a late word of the lecture does not stop the way home', '#home')
    waiting = []
    v.page.route('**/Lecture_09*', lambda route: waiting.append(route))
    v.open('solid')
    v.lecture()
    for _ in range(2):  # past a lecture that is still loading
        v.page.click('.here .next')
        v.page.wait_for_timeout(300)
    v.wait("document.querySelector('.deck iframe:last-child')?.classList.contains('on')")
    v.page.wait_for_timeout(500)
    v.check('no lecture stays underneath', v.page.locator('.deck iframe').count() == 1)
    for route in waiting:
        route.continue_()
    v.page.unroute('**/Lecture_09*')
    v.open('work-git')
    steps = v.page.locator('#work-version-control [role=tab]')
    for i in range(steps.count()):
        steps.nth(i).click()
        v.check(
            f'step {i + 1} is shown alone', v.page.locator('#work-version-control [role=tabpanel]:visible').count() == 1
        )
    v.page.keyboard.press('Escape')
    v.rest()
    v.at('Escape closes it', '#assignments')
    v.page.keyboard.press('Escape')
    v.rest()
    v.at('Escape leads home', '#home')
    v.hover('patterns')
    x, y = v.page.evaluate(
        "(() => { const r = document.querySelector(`.place[data-id='patterns'] .mark.read`).getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()"
    )
    v.page.mouse.move(x, y, steps=4)
    v.check('the caption names the reading', v.caption() == 'Reading', v.caption())
    v.page.mouse.click(x, y)
    v.page.wait_for_timeout(600)
    v.at('the book opens the reading', '#read-patterns')
    wrong = v.page.evaluate(
        "[...document.querySelectorAll('.look a b, .look div b')].filter(b => getComputedStyle(b).textDecorationLine.includes('underline') !== !!b.closest('a')).map(b => b.textContent)"
    )
    v.check('a row that is a link looks like one, and no other row', not wrong, wrong[:3])
    lifted = (
        "[...document.querySelectorAll('.view.on .leaf')].filter(l => getComputedStyle(l).transform !== 'none').length"
    )
    for arrow, reading in (('next', 'solid'), ('next', 'testing'), ('prev', 'solid'), ('next', 'testing')):
        v.page.click(f'.here .{arrow}')
        v.page.wait_for_timeout(800)
        v.at('a page turns', f'#read-{reading}')
        v.check('one reading at a time', v.page.locator('.view.on').count() == 1)
        v.check('both pages of the book lie flat', v.page.evaluate(lifted) == 0, reading)
    v.tab('projects')
    v.at('Projects', '#projects')
    link = "document.querySelector(`.place[data-id='requirements'] .bead`).getAttribute('href')"
    for tab, want in (('assignments', '#work-requirements'), ('lectures', 'lectures/Lecture_02_Requirements')):
        v.tab(tab)
        leads = v.page.evaluate(link)
        v.check(f'the link of a picture on the tab {tab}', leads.startswith(want), leads)
    for unknown in ('nonsense', 'read-introduction', 's01', '%', 'constructor', 'read-__proto__'):
        v.open(unknown)
        v.check(
            'an unknown address shows the timeline', v.page.get_attribute('#semester', 'data-scene') == 'home', unknown
        )
        v.tab('readings')
        v.page.evaluate('address => { location.hash = address }', unknown)
        v.rest()
        v.check('and leads there from a tab', v.page.get_attribute('#semester', 'data-scene') == 'home', unknown)


def wording(new):
    """What the page itself says: no number that nobody sees, one spelling, and code that works when it is typed."""
    v = new()
    v.open()
    found = v.page.evaluate("""() => {
        const all = document.body.cloneNode(true);
        for (const e of all.querySelectorAll('script, noscript, style, pre, svg')) e.remove();
        return [...all.textContent.matchAll(/.{0,20}(?:'|chat bot|\\bLectures? \\d).{0,20}/g)].map(String);
    }""")
    v.check('curly apostrophes, a chatbot, no numbers of lectures', not found, found[:4])
    codes = v.page.evaluate(
        "[...document.querySelectorAll('pre')].map(e => [e.textContent, getComputedStyle(e).fontVariantLigatures])"
    )
    joined = [text[:30] for text, how in codes if how != 'none']
    v.check('the signs of code stand apart', codes and not joined, joined[:3])
    stay = [text for text, _ in codes if 'git clone' in text and '\ncd ' not in text.split('git clone')[1]]
    v.check('whoever clones a repository goes into it', not stay, stay[:1])


def beside(new, part=0, parts=1):
    """A click beside an open page closes it and leads back to where it was opened."""
    ways = [  # where somebody is, what they open, and where they are afterwards
        ('home', 'read-patterns'),
        ('home', 'work-patterns'),
        ('home', 'about'),
        ('lectures', 'read-scrum'),
        ('lectures', 'ai'),
        ('readings', 'read-security'),
        ('assignments', 'work-version-control'),
        ('assignments', 'work-uml'),
        ('assignments', 'work-coverage'),
        ('projects', 'project'),
        ('projects', 'about'),
        ('read-solid', 'ai'),
    ]
    for size in ((1440, 789), (390, 844), (834, 1112), (844, 342)):
        v = new(*size, has_touch=size != (1440, 789), reduced_motion='reduce')
        v.open()
        team = v.page.evaluate("document.querySelector('.teams .place')?.dataset.id")
        for i, (view, opened) in enumerate(ways[part::parts]):
            if opened == 'project':
                if not team:
                    continue
                opened = team
            where = f'{size[0]}x{size[1]} {opened} from {view}'
            for k in range(4 if size[0] == 1440 else 2):
                v.page.evaluate('address => { location.hash = address }', view)
                v.rest()
                v.page.evaluate('address => { location.hash = address }', opened)
                v.rest()
                v.at(f'{where} opens', f'#{opened}')
                if not k:
                    v.page.wait_for_timeout(500)  # before that, a click may be the second half of a double click
                    for kind, x, y in v.page.evaluate(ON, size[0] != 1440)[i % 2 :: 2]:
                        (v.page.mouse.click if size[0] == 1440 else v.page.touchscreen.tap)(x, y)
                        if v.hash() != f'#{opened}':
                            v.at(f'{where}: a click on {kind} at {x}, {y} changes nothing', f'#{opened}')
                            v.page.evaluate('address => { location.hash = address }', opened)
                            v.rest()
                v.beside(k + i)
                v.at(f'{where} closes', f'#{view}')
                shown = [x for x in (v.page.get_attribute('.view.on', 'id'),) if x] if '-' in view else []
                v.check(f'{where} is gone', v.page.locator('.view.on').count() == len(shown), shown)
        v.page.context.close()


def misses(new):
    """What looks like a click beside an open page, but is none; and all the ways to the same page."""
    v = new()
    v.open()
    v.hover('patterns')
    mark = "(() => { const r = document.querySelector(`.place[data-id='patterns'] .mark.read`).getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()"
    v.page.mouse.dblclick(*v.page.evaluate(mark))
    v.page.wait_for_timeout(700)
    v.at('a double click opens a reading and leaves it open', '#read-patterns')
    x, y = v.page.evaluate(BESIDE, 12)[0]
    for what, there, then in (
        ('from the words to the ground', (720, 400), (x, y)),
        ('from the ground to the words', (x, y), (720, 400)),
        ('along the ground', (x, y), (x, y + 60)),
    ):
        v.page.mouse.move(*there)
        v.page.mouse.down()
        v.page.mouse.move(*then, steps=4)
        v.page.mouse.up()
        v.page.wait_for_timeout(60)
        v.at(f'a drag {what} changes nothing', '#read-patterns')
    # in WebKit without a window, the menu of a right click would swallow all that follows
    v.page.evaluate("addEventListener('contextmenu', (e) => e.preventDefault(), { once: true })")
    v.page.mouse.click(x, y, button='right')
    v.at('nor does the other button', '#read-patterns')
    v.page.keyboard.press('Escape')
    v.rest()
    v.at('Escape closes it, too', '#home')
    v.check('the focus is back on its picture', v.focus() == 'patterns', v.focus())

    v.tab('lectures')
    v.page.evaluate("location.hash = 'read-scrum'")
    v.rest()
    for _ in range(2):
        v.page.click('.here .next')
        v.page.wait_for_timeout(700)
    v.beside()
    v.at('after two arrows it still leads back to the lectures', '#lectures')
    v.page.evaluate("location.hash = 'read-uml'")
    v.rest()
    v.tab('assignments')
    v.at('a tab leads to the assignment', '#work-uml')
    v.beside()
    v.at('then all assignments lie below it', '#assignments')
    v.home()
    v.page.evaluate("location.hash = 'work-testing'")
    v.rest()
    v.page.click('#work-testing .try')
    v.lecture()
    v.page.go_back()
    v.wait('location.hash === "#work-testing" && document.querySelector(".deck").hidden')
    v.rest()
    v.beside(1)
    v.at('Back to an assignment remembers where it was opened', '#home')
    v.tab('lectures')
    v.page.evaluate("location.hash = 'about'")
    v.rest()
    v.page.reload()
    v.wait('document.fonts.status === "loaded"')
    v.page.wait_for_timeout(900)
    v.rest()
    v.at('it stays open when it is loaded again', '#about')
    v.beside()
    v.at('and still leads back', '#lectures')
    team = v.page.evaluate("document.querySelector('.teams .place')?.dataset.id")
    for address, below in (
        ('read-scrum', 'readings'),
        ('work-git', 'assignments'),
        ('about', 'home'),
        ('ai', 'home'),
        *([(team, 'projects')] if team else []),
    ):
        v.open(address)
        v.beside(2)
        v.at(f'{address} by its address lies on', f'#{below}')
    v.open('read-scrum')
    v.page.wait_for_timeout(300)
    bar = v.page.locator('.here').bounding_box()
    v.page.mouse.click(bar['x'] - 60 if bar['x'] > 700 else 700, bar['y'] + bar['height'] / 2)
    v.rest()
    v.at('a free part of the bar closes it, too', '#readings')
    for size in ((1440, 789), (390, 844)):
        v = new(*size, has_touch=size[0] < 900)
        v.open('work-uml')
        v.page.locator('#work-uml [role=tab]').nth(3).click()
        draw = v.page.locator('#work-uml .part:not([hidden]) .draw')
        small = draw.bounding_box()['width']
        draw.dblclick()
        v.page.wait_for_timeout(500)
        v.check('a double click shows a diagram large, and leaves it so', v.page.is_visible('.magnified svg'))
        large = v.page.locator('.magnified svg').bounding_box()['width']
        v.check('it is larger than before', large > 1.3 * small, f'{small:.0f} to {large:.0f}')
        (v.page.touchscreen.tap if size[0] < 900 else v.page.mouse.click)(size[0] / 2, 5)
        v.page.wait_for_timeout(600)
        v.check('a click beside it closes it', not v.page.is_visible('.magnified'))
        v.at('and leaves the assignment open', '#work-uml')


def under(new):
    """A page opened from a lecture leads back to its slide. A note does not even close the lecture."""
    for size in ((1440, 789), (390, 844)):
        v = new(*size, has_touch=size[0] < 900)
        v.open('testing-s04')
        v.lecture()
        v.tab('readings')
        v.wait('document.querySelector(".deck").hidden')
        v.at('a tab opens the reading of the lecture', '#read-testing')
        v.beside()
        v.lecture()
        v.at('beside it is the slide again', '#testing-s04')
        v.wait("document.querySelector('.deck iframe').contentDocument.querySelector('.present')?.id === 's04'")
        v.open('testing')
        v.lecture()
        v.page.evaluate("document.querySelector('.deck iframe').contentWindow.mine = true")
        same = "document.querySelector('.deck iframe')?.contentWindow.mine === true"
        for how in ('a click beside it', 'Escape', 'Back'):
            v.page.frames[-1].click('.present a[href="../index.html#ai"]')
            v.wait('location.hash === "#ai" && document.activeElement.textContent === "AI-use statement"')
            v.page.wait_for_timeout(600)
            v.check('the statement lies on the lecture', v.page.evaluate(same))
            v.check('its words show', not v.page.evaluate(LOOK), v.page.evaluate(LOOK))
            top = "document.elementFromPoint(innerWidth / 2, document.querySelector('.note.ai').getBoundingClientRect().y + 40).closest('.note')"
            v.check('nothing covers it', v.page.evaluate(f'!!{top}'))
            v.check('the bar still names the lecture', v.page.inner_text('.here b') == 'Testing')
            if how == 'Escape':
                v.page.keyboard.press('Escape')
            elif how == 'Back':
                v.page.go_back()
            else:
                v.beside()
            v.wait('location.hash === "#testing"')
            v.page.wait_for_timeout(200)
            v.check(f'{how} leads back to the same slide', v.page.evaluate(same))
            v.check('no page stays open', v.page.locator('.view.on').count() == 0)
            v.check('the lecture has the keys', v.focus() == 'IFRAME', v.focus())
        v.page.keyboard.press('End')
        v.wait("document.querySelector('.deck iframe').contentDocument.querySelector('.present').id !== 's01'")
        v.page.evaluate("location.hash = 'ai'")
        v.page.wait_for_timeout(500)
        last = v.page.frames[-1].evaluate("document.querySelector('.present').id")
        v.beside(1)
        v.at('a note leads back to any slide', f'#testing-{last}')
        v.page.evaluate("location.hash = 'ai'")
        v.page.wait_for_timeout(500)
        v.page.click('.here .next')
        v.page.wait_for_timeout(1200)
        v.lecture()
        v.at('the arrows still lead to the next lecture', '#inputs')
        v.check('one lecture at a time', v.page.locator('.deck iframe').count() == 1)
        v.page.evaluate("location.hash = 'ai'")
        v.page.wait_for_timeout(500)
        v.home()
        v.at('Home closes both', '#home')
        v.check('nothing stays open', v.page.locator('.view.on, .deck iframe').count() == 0)
        v.page.context.close()


def slips(new):
    """In a lecture, a click beside the list of slides or an enlarged picture closes it."""
    zoomed = "document.body.classList.contains('zoomed')"
    listed = "getComputedStyle(document.querySelector('.list')).visibility === 'visible' && document.querySelector('.list').getBoundingClientRect().x < innerWidth - 9"
    free = """(() => { // a free part of the bar below the slide, 12 px from its buttons
        const r = document.querySelector('.foot').getBoundingClientRect(), up = parent.document.querySelector('.deck iframe').getBoundingClientRect().y;
        const bar = (x, y) => { const e = document.elementFromPoint(x, y); return e?.closest('.foot') && !e.closest('button'); };
        for (let y = r.y + 12; y < r.bottom - 12; y += 4)
            for (let x = 12; x < innerWidth - 12; x += 4)
                if ([-12, 0, 12].every(a => [-12, 0, 12].every(b => bar(x + a, y + b)))) return [x, y + up];
        return null;
    })()"""
    for size in ((1024, 768), (1440, 789), (390, 844)):
        tap, narrow = size[0] == 390, size[0] < 1180
        v = new(*size, has_touch=tap, reduced_motion='reduce')
        press = v.page.touchscreen.tap if tap else v.page.mouse.click
        v.open('testing-s03')
        v.lecture()
        x, y, _ = v.middle('.present svg.fig')
        for how in ('the slide', 'the bar of the page', 'the bar of the lecture', 'Escape') if narrow else ():
            v.page.frames[-1].click('.lister')
            v.page.wait_for_timeout(200)
            v.check('the list is open', v.inside(listed), size)
            spot = {'the slide': (size[0] - 360, y), 'the bar of the page': v.title()}.get(how) or v.inside(free)
            if how == 'Escape' or not spot:
                v.page.keyboard.press('Escape')
            else:
                press(*spot)
            v.page.wait_for_timeout(200)
            v.check(f'{how} closes the list', not v.inside(listed), size)
            v.check('and enlarges nothing', not v.inside(zoomed), size)
            v.at('and leads nowhere', '#testing-s03')
        for how in (
            'the same picture',
            'the bar of the page',
            'the bar of the lecture',
            'its name in the list',
            'Escape',
        ):
            press(x, y)
            v.page.wait_for_timeout(200)
            v.check(f'a click enlarges the picture ({how})', v.inside(zoomed), size)
            spot = {'the same picture': (x, y), 'the bar of the page': v.title()}.get(how) or v.inside(free)
            if how == 'its name in the list':
                if narrow:
                    v.page.frames[-1].click('.lister')
                    v.page.wait_for_timeout(200)
                v.page.frames[-1].click('.list [aria-current]')
            elif how == 'Escape' or not spot:
                v.page.keyboard.press('Escape')
            else:
                press(*spot)
            v.page.wait_for_timeout(250)
            v.check(f'{how} makes it small again', not v.inside(zoomed), size)
            v.at('and leads nowhere', '#testing-s03')
        press(x, y)
        v.page.wait_for_timeout(200)
        v.page.frames[-1].click('.marks button')
        v.page.wait_for_timeout(100)
        v.check('a step leaves it large', v.inside(zoomed), size)
        v.page.context.close()


def projects(new):
    """One picture for each project, without a timeline. A click shows its overview beside the picture."""
    v = new()
    v.open('projects')
    everybody = "[...document.querySelectorAll('.teams .place')].map(p => p.dataset.id)"
    teams = v.page.evaluate(everybody)
    seen = """[...document.querySelectorAll('.places .place')].filter(p => +getComputedStyle(p).opacity > .1).length
        + ['white', 'string', 'team.t0'].filter(k => { const r = document.querySelector('.lines .' + k).getBoundingClientRect(); return r.width > 1 && r.top < innerHeight; }).length"""
    v.check('there is no timeline on this page', v.page.evaluate(seen) == 0, v.page.evaluate(seen))
    v.open()
    v.click('final-demos')
    v.rest()
    v.at('a project meeting leads to the projects', '#projects')
    v.open('project-nobody')
    v.check('so does a project that has left', v.page.get_attribute('#semester', 'data-scene') == 'projects')
    for team in teams:
        v.open('projects')
        small = v.spot(team)[2]
        v.hover(team)
        x, y, large = v.spot(team)
        name = v.page.get_attribute(f".place[data-id='{team}']", 'data-title')
        link = v.page.get_attribute(f".place[data-id='{team}'] .bead", 'href')
        v.check(f'the link of {team} also works in a new tab', link == f'#{team}', link)
        v.check(f'{team} grows', large > small, f'{small:.0f} to {large:.0f}')
        v.check(f'{team} stays inside', x - large / 2 >= -1 and x + large / 2 <= 1441 and y - large / 2 >= 53)
        v.check(f'the caption names {team}', v.caption() == name, v.caption())
        v.click(team)
        v.rest()
        v.at(f'a click opens {team}', f'#{team}')
        x, y, largest = v.spot(team)
        parts = v.page.locator('.view.on dd').all_inner_texts()
        v.check(f'{team} says problem, work and output', len(parts) == 3 and all(len(p) > 15 for p in parts), parts)
        words = v.page.locator('.view.on .brief').bounding_box()
        v.check(f'the picture of {team} stands beside its words', x + largest / 2 < words['x'], words)
        v.check('and is large', largest > 1.5 * small, f'{small:.0f} to {largest:.0f}')
        v.check('its name is in the bar', v.page.inner_text('.here b') == name)
        v.page.mouse.move(x - largest / 3, y, steps=3)
        v.wait("document.querySelector('.team.large canvas')?.style.visibility === ''")
    if len(teams) > 1:
        v.open(teams[0])
        v.page.click('.here .next')
        v.rest()
        v.at('the arrow leads to the next project', f'#{teams[1]}')
        v.page.keyboard.press('ArrowLeft')
        v.rest()
        v.at('the key leads back', f'#{teams[0]}')
        for _ in teams[1:]:
            v.page.click('.here .next')
        v.rest()
        v.page.wait_for_timeout(400)
        v.at('quick clicks lead to the last project', f'#{teams[-1]}')
        shown = "document.querySelectorAll('.view.on').length === 1 && document.querySelectorAll('.team.large').length === 1"
        v.check('and only that one is open', v.page.evaluate(shown))
    v.tab('projects')
    v.at('the tab shows all projects', '#projects')
    v.page.evaluate(f"document.querySelector(`.place[data-id='{teams[-1]}'] .bead`).focus({{ focusVisible: true }})")
    v.page.keyboard.press('Enter')
    v.page.wait_for_timeout(700)
    v.at('Enter opens a project', f'#{teams[-1]}')
    v.check('its heading has the focus', v.focus() == 'H2', v.focus())
    v.page.go_back()
    v.page.wait_for_timeout(1000)
    v.check('and its picture has it afterwards', v.focus() == teams[-1], v.focus())
    v.home()
    v.at('Home leads back', '#home')


def hover(new):
    """Every picture grows under the pointer, stays inside the window and tells its ideas."""
    v = new(1440, 900)
    v.open()
    for stop in v.page.evaluate("[...document.querySelectorAll('.places .place')].map(p => p.dataset.id)"):
        v.page.mouse.move(700, 100)
        v.rest()
        small = v.spot(stop)[2]
        v.hover(stop)
        x, y, large = v.spot(stop)
        v.check(f'{stop} grows', large > small, f'{small:.0f} to {large:.0f}')
        v.check(f'{stop} stays inside', x - large / 2 >= -1 and x + large / 2 <= 1441 and y - large / 2 >= 53)
        place = f".place[data-id='{stop}']"
        v.check(f'the caption names {stop}', v.caption() == v.page.get_attribute(place, 'data-title'), v.caption())
        if v.page.get_attribute(place, 'data-deck'):
            said = set()
            for part in (0.08, 0.5, 0.92):
                v.page.mouse.move(x + large * 0.72 * (part - 0.5), y)
                v.page.wait_for_timeout(60)
                said.add(v.page.inner_text('.say p'))
            v.check(f'{stop} tells several ideas', len(said) > 1, said)
        v.wait(f"document.querySelector(`{place} canvas`)?.style.visibility === ''")
        off = v.page.evaluate(
            f"""(() => {{ const c = document.querySelector(`{place} canvas`), pen = c.getContext('2d');
                const ground = getComputedStyle(c.parentElement).backgroundColor.match(/\\d+/g);
                const at = share => [...pen.getImageData(c.width * share, c.width * share, 1, 1).data].slice(0, 3);
                return [0.02, 0.1].map(share => Math.max(...at(share).map((x, i) => Math.abs(x - ground[i])))); }})()"""
        )  # beside the picture, and in the corner of the picture itself
        v.check(f'{stop} keeps its ground when it moves', max(off) < 4, off)


HAND = """(() => { // a click changes the address and leads nowhere, so the next one can follow at once
  let last = 0, longest = 0;
  addEventListener('hashchange', e => window.stay && e.stopImmediatePropagation(), true);
  addEventListener('pointermove', () => {
    const time = performance.now();
    if (last) longest = Math.max(longest, time - last);
    last = time;
  }, true);
  window.held = () => { // for how long the mouse was held up on its way, since somebody asked last
    const time = longest;
    last = longest = 0;
    return time;
  };
})()"""


def aims(new, part=0, parts=1):
    """Whoever goes straight to a sign, a picture or a book and clicks, sooner or later, gets it: nothing runs away or comes between."""
    sizes = ((1440, 900), (1366, 657), (1536, 730), (1280, 720), (1920, 1080), (1024, 768))
    for width, height in sizes[part::parts]:
        v = new(width, height)
        v.page.add_init_script(HAND)
        for view in ('home', 'readings'):
            v.page.evaluate('window.stay = false')
            v.open(view)
            v.page.mouse.move(width / 2, 4)
            v.rest()
            if view == 'home':
                off = v.page.evaluate(PENCILS)
                v.check(f'{width}x{height}: each drawing is in the middle of its sign', off and max(off) < 1, off)
            v.page.evaluate('window.stay = true')
            missed, goals = [], v.page.evaluate(AIMS, view)
            for i, (goal, x, y, wide, on) in enumerate(goals):
                x, y, wait = x + wide * (i % 3 - 1) / 6, y + wide * (i % 5 - 2) / 12, (0, 150, 60, 300, 600)[i % 5]
                way = [(width / 2, height / 2), (x, y)]
                if on and i % 2:  # a hand often stops a little short of a sign, on its picture
                    way.insert(1, (x + (on[0] - x) / 2, y + (on[1] - y) / 2))
                for _ in range(5):
                    got, held = aimed(v, way, wait)
                    if held < 70:  # on a busy computer the mouse gets stuck on its way; then it has rested there
                        break
                if got != goal:
                    missed.append(f'{goal} after {wait} ms: {got}')
            v.check(f'{width}x{height} {view}: a straight way and a click', len(goals) > 20 and not missed, missed)
        v.page.evaluate('window.stay = false')
        for stop, sign in (('patterns', 'read'), ('unit-testing', 'work')):
            v.open()
            v.hover(stop)
            mark = v.page.locator(f'.place[data-id={stop}] .mark.{sign}').bounding_box()
            v.page.mouse.move(mark['x'] + mark['width'] / 2, mark['y'] + mark['height'] / 2, steps=6)
            v.rest()
            v.page.mouse.click(mark['x'] + mark['width'] / 2, mark['y'] + mark['height'] / 2)
            v.page.wait_for_timeout(300)
            v.at(f'{width}x{height}: a click on a sign of a large picture', f'#{sign}-{stop}')
        v.page.context.close()


def aimed(v, way, wait):
    """Moves the mouse along a way and clicks at its end. Says where that leads, and for how long the mouse was held up."""
    v.page.mouse.move(*way[0])
    v.page.evaluate('held()')
    held = 0
    for n, (x, y) in enumerate(way[1:]):
        a, b = way[n]
        for k in range(1, 13):
            v.page.mouse.move(a + (x - a) * k / 12, b + (y - b) * k / 12)
            v.page.wait_for_timeout(8)
        held = max(held, v.page.evaluate('held()'))
        v.page.wait_for_timeout(wait if (x, y) == way[-1] else 180)
    v.page.mouse.down()
    v.page.wait_for_timeout(30)
    v.page.mouse.up()
    v.page.wait_for_timeout(20)
    got = v.hash()
    v.page.evaluate("history.replaceState(null, '', '#nowhere')")
    v.page.mouse.move(v.page.viewport_size['width'] / 2, 4)
    v.rest()
    return got, held


def words(new, part=0, parts=1):
    """Nothing ever lies on a word: not at rest, not under the pointer, not on the way to another tab."""
    screens = [(1728, 1000), (1440, 789), (1024, 600), (390, 844), (1920, 1080), (1280, 720), (768, 1024), (844, 390)]
    screens.append((740, 320))  # so low that the pictures stand without names
    places = """() => [...document.querySelectorAll('.place .pic, .tome')].map(e => {
        const r = e.getBoundingClientRect(), s = getComputedStyle(e.closest('li'));
        return s.visibility !== 'hidden' && s.opacity > .5 && r.width > 5 && [r.x + r.width / 2, r.y + r.height / 2];
    }).filter(Boolean)"""
    for width, height in screens[part::parts]:
        v = new(width, height)
        v.page.add_init_script(f"document.addEventListener('DOMContentLoaded', {COVERED})")
        v.page.goto(v.address)
        v.page.wait_for_timeout(6500)  # the first seconds, when nobody touches anything

        def nothing(what, v=v, size=f'{width}x{height}'):
            frames, found = v.page.evaluate('[covered.frames, [...covered.found]]')
            v.check(
                f'{size} {what}: nothing lies on a word', frames > 20 and not found, f'{frames} frames, {found[:4]}'
            )
            v.page.evaluate('covered.frames = 0; covered.found.clear()')

        nothing('at the beginning')
        for view in ('home', 'lectures', 'readings', 'assignments', 'projects', 'project', 'projects'):
            if view == 'project':
                v.page.evaluate(
                    "addEventListener('hashchange', () => window.waits = !!document.querySelector('.waiting .view.on'), { once: true })"
                )  # runs right after the page's own listener, before anything is drawn
                v.click(v.page.get_attribute('.teams .place', 'data-id'))
                v.page.wait_for_timeout(900)
                v.check(f'{width}x{height}: the words of a project wait at once', v.page.evaluate('waits'))
            elif view != 'home':
                v.page.click(f'.tabs [data-tab={view}]')
                v.page.wait_for_timeout(900)
            stops = v.page.evaluate(places) if view != 'project' else []
            for i, (x, y) in enumerate(stops):
                v.page.mouse.move(x, y, steps=2)
                v.page.wait_for_timeout(380 if i % 5 == 0 else 60)
            v.page.mouse.move(2, height - 2)
            v.page.wait_for_timeout(400)
            nothing(view)
            for i in range(len(stops)):
                v.page.keyboard.press('ArrowRight')
                v.page.wait_for_timeout(380 if i % 5 == 0 else 60)
            v.page.keyboard.press('Tab')  # to a sign, where there is one
            v.page.wait_for_timeout(400)
            v.page.evaluate('document.activeElement.blur()')
            if stops:
                nothing(f'{view} with the keys')
        v.page.context.close()


def ways(new, part=0, parts=1):
    """Between the views, and while a lecture opens and closes, nothing lies on a word; and afterwards every word is back."""
    for width, height in ((1440, 789), (390, 844), (844, 390))[part::parts]:
        size = f'{width}x{height}'
        for way in WAYS:
            v = new(width, height)
            v.page.add_init_script(f"document.addEventListener('DOMContentLoaded', {ABOVE})")
            v.open()
            one, two = v.page.evaluate("[...document.querySelectorAll('.teams .place')].map(p => p.dataset.id)")[:2]
            for step in way.replace('@project', '@' + one).replace(' project ', f' {two} ').split():
                goal, before = step.strip('@!'), v.page.evaluate('above.steps')
                if step == '<':
                    v.page.go_back()
                elif step[0] == '@':
                    x, y = v.page.evaluate(SPOT, goal)
                    v.page.mouse.move(x, y, steps=4)
                    v.page.wait_for_timeout(350)
                    v.page.mouse.click(*v.page.evaluate(SPOT, goal))
                else:
                    v.page.evaluate('address => { location.hash = address }', goal)
                v.wait(f'above.steps > {before}')
                if step[-1] == '!':
                    v.page.wait_for_timeout(180)
                    continue
                with contextlib.suppress(TooLate):  # the check below says what is missing
                    v.page.wait_for_function(f'!({MISSING})().length', polling=150)
                v.page.wait_for_timeout(250)
                frames, found = v.page.evaluate('[above.frames, [...above.found]]')
                v.page.evaluate('above.frames = 0; above.found.clear()')
                here = f'{size} {way.split()[0]} … {step}'
                v.check(f'{here}: nothing lies on a word', frames > 8 and not found, f'{frames} frames, {found[:4]}')
                missing = v.page.evaluate(MISSING)
                v.check(f'{here}: every word is there', not missing, missing)
            v.page.context.close()
        v = new(width, height)
        v.open('lectures')
        for view in ('home', 'assignments', 'projects', 'lectures'):  # the pointer never stops
            v.tab(view) if view != 'home' else v.page.click('.bar .home')
            for i in range(30):
                v.page.mouse.move(width * (0.2 + 0.6 * (i % 10) / 9), height * (0.4 + 0.1 * (i % 3)))
                v.page.wait_for_timeout(50)
            away = v.page.evaluate("document.querySelector('.flying') !== null")
            v.check(f'{size} {view}: the names come although the pointer moves', not away)


def windows(new, part=0, parts=1):
    """In a window of any size: no error, and nothing lies on a word."""
    v = new(1280, 720, reduced_motion='reduce')
    v.page.add_init_script(f"document.addEventListener('DOMContentLoaded', {COVERED})")
    ask = """async () => {
        const frame = () => new Promise(requestAnimationFrame);
        for (let i = 0; i < 3; i++) await frame();
        covered.found.clear();
        for (let i = 0; i < 2; i++) await frame();
        const there = [...document.querySelectorAll('.place .pic, .tome :is(.spine, .front)')].filter(e => {
            const r = e.getBoundingClientRect();
            return r.width > 8 && r.height > 8 && r.right > 0 && r.left < innerWidth && e.checkVisibility({ opacityProperty: true, visibilityProperty: true });
        });
        if (there.length < 12) covered.found.add(`only ${there.length} pictures are there`);
        return [...covered.found].slice(0, 3);
    }"""
    for view in ('home', 'lectures', 'assignments', 'readings', 'projects'):
        v.page.set_viewport_size({'width': 1280, 'height': 720})
        v.open(view)
        sizes = [(w, h) for w in range(320, 2001, 120)[part::parts] for h in range(280, 1121, 80)]
        found = {}
        for width, height in sizes:
            v.page.set_viewport_size({'width': width, 'height': height})
            if bad := v.page.evaluate(ask):
                found[f'{width}x{height}'] = bad
        v.check(f'{view} in {len(sizes)} windows: nothing lies on a word', not found, [*found.items()][:4])


def captions(new):
    """The words below the pictures stay in their own place, for every picture and every idea of it."""
    sweep = (
        """() => {
      """
        + LINES
        + CLEAR
        + """
      const say = document.querySelector('.say'), box = document.querySelector('.caption').getBoundingClientRect(), found = new Set();
      const links = [...document.querySelectorAll('.extra a')], seen = () => links.filter(e => clear(e) > .5).flatMap(e => lines(e));
      let read = 0;
      for (const e of document.querySelectorAll('.place .pic, .tome')) {
        const r = e.getBoundingClientRect(), s = getComputedStyle(e.closest('li'));
        if (s.visibility === 'hidden' || s.opacity < .5 || r.width < 5) continue;
        for (let share = .05; share < 1; share += .1) {
          const at = { clientX: r.x + r.width * share, clientY: r.y + r.height / 2, pointerType: 'mouse', bubbles: true };
          e.dispatchEvent(new PointerEvent('pointermove', at));
          if (say.hidden || !say.offsetHeight) continue;
          read++;
          const near = seen();
          for (const [l, t, right, b] of lines(say))
            if (t < box.top - .5 || b > innerHeight + .5 || l < 0 || right > innerWidth || near.some(([L, T, R, B]) => l < R + 6 && right > L - 6 && t < B && b > T))
              found.add(say.textContent.trim().slice(0, 40));
        }
      }
      return [read, [...found].slice(0, 3)];
    }"""
    )
    for width, height in [*SCREENS, (430, 932), (740, 280), (375, 553), (360, 560)]:
        v = new(width, height, reduced_motion='reduce')
        for view in ('home', 'lectures', 'assignments', 'readings', 'projects'):
            v.open(view)
            read, found = v.page.evaluate(sweep)
            v.check(f'{width}x{height} {view}: the words below fit', not found and read > 20, [read, found])
        v.page.context.close()


def people(new, part=0, parts=1):
    """Whoever is pointed at in a slide comes closer, but never over a word. So does an object, if it has the room."""
    v = new(1280, 720, reduced_motion='reduce')
    grown, total = [0, 0], [0, 0]  # people, objects
    for deck in sorted((DOCS / 'lectures').glob('*.html'))[part::parts]:
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck.name}')
        v.page.wait_for_selector('body.ready')
        for slide in v.page.evaluate("[...document.querySelectorAll('section:has(.who)')].map(s => s.id)"):
            v.page.evaluate('address => { location.hash = address }', slide)
            v.wait(f"document.querySelector('.present').id === '{slide}'")
            v.page.evaluate("document.querySelector('.marks button:last-child')?.click()")
            for i in range(v.page.locator('.present .who').count()):
                v.page.mouse.move(2, 2)
                v.page.wait_for_timeout(20)
                before = v.page.evaluate(FIGURE, i)
                v.page.mouse.move(*before['at'])
                v.page.wait_for_timeout(40)
                after = v.page.evaluate(FIGURE, i)
                total[before['thing']] += 1
                grown[before['thing']] += after['wide'] > before['wide'] * 1.1
                hides = after['hidden'] > before['hidden']
                v.check(f'{deck.name[:10]} {slide}: person {i} hides no word', not hides, [before, after])
    v.check('nearly all people come closer', grown[0] > total[0] * 0.8, f'{grown[0]} of {total[0]}')
    v.check('most objects come closer', grown[1] > total[1] * 0.5, f'{grown[1]} of {total[1]}')


def staff(new):
    """Everybody who taught the course has a portrait or initials beside the name, and never over a word."""
    covered = (
        """i => {
  """
        + LINES
        + """
  const face = document.querySelectorAll('.staff :is(img, i)')[i], f = face.getBoundingClientRect();
  return lines(document.querySelector('.intro'), face).filter(([l, t, r, b]) => l < f.right && r > f.left && t < f.bottom && b > f.top).length;
}"""
    )
    for width, height in ((1440, 789), (1100, 700), (768, 1024), (390, 664), (320, 568)):
        v = new(width, height)
        v.open()
        faces, names = v.page.locator('.staff :is(img, i)'), v.page.locator('.staff b')
        v.check(f'{width}: a face for every name', faces.count() == names.count() > 1, faces.count())
        loaded = "[...document.querySelectorAll('.staff img')].filter(i => !i.naturalWidth).map(i => i.src)"
        v.check(f'{width}: every portrait is there', not v.page.evaluate(loaded), v.page.evaluate(loaded))
        for i in range(faces.count()):
            faces.nth(i).hover()
            v.page.wait_for_timeout(300)
            v.check(f'{width}: face {i} covers no word', v.page.evaluate(covered, i) == 0)


GAME = """() => {
  const game = document.querySelector('.present [data-scene=board]'), cells = [...game.querySelectorAll('.cell')];
  const spots = cells.map(c => c.dataset.at.split(' '));
  return {
    cells: cells.map(c => ({ ...c.dataset })),
    at: [...game.querySelectorAll('.token')].map((t, i) =>
      spots.findIndex(s => s[i] === t.style.transform.match(/[-.\\d]+/g).join())),
    money: [...game.querySelectorAll('.cash')].map(c => +c.textContent.replace('−', '-').replace('$', '')),
    turn: [...game.querySelectorAll('.player')].findIndex(p => p.matches('.on')),
    faces: [...game.querySelectorAll('.die')].map(d => +d.dataset.face),
    rule: game.querySelector('.rule.on').dataset.rule,
    no: +game.querySelector('.rule.on').dataset.no,
    arrows: [...game.querySelectorAll('.turn text')].map(t => t.textContent),
    lit: [...document.querySelectorAll('.present li.now')].filter(l => l.offsetWidth).map(l => l.textContent.trim().split(' ')[0]),
    cards: [...document.querySelectorAll('.luck')].map(c => ({ ...c.dataset })),
  };
}"""


def turn(game, faces, top):
    """The rules of the board game once more, written from its requirements: the board after a toss, and the next card."""
    cells, at, money = [dict(c) for c in game['cells']], [*game['at']], [*game['money']]
    me, way = game['turn'], sum(faces)
    while way:
        for _ in range(abs(way)):
            at[me] = (at[me] + (1 if way > 0 else -1)) % len(cells)
            money[me] += 100 if way > 0 and at[me] == 0 else 0
        cell, way = cells[at[me]], 0
        kind = rule = cell['kind']
        if kind == 'chance':
            card, top = game['cards'][top % len(game['cards'])], top + 1
            money[me] += int(card.get('cash', 0))
            way = int(card.get('move', 0))
            if 'to' in card:
                way = next(n for n in range(1, 25) if cells[(at[me] + n) % 24]['kind'] == card['to'])
        elif kind == 'airport':
            money[me] -= 50
            at[me] = next(i for i, c in enumerate(cells) if c['kind'] == kind and i != at[me])
        elif kind == 'road':
            money[me] -= 20
        elif 'price' in cell:
            price, owner = int(cell['price']), cell.get('owner')
            if owner is None:
                rule = 'home'
                if money[me] >= price:
                    money[me] -= price
                    cell['owner'] = str(me)
            elif owner == str(me):
                rule = 'own'
            else:
                whole = kind == 'home' and all(c.get('owner') == owner for c in cells if c.get('set') == cell['set'])
                rent = 25 if kind == 'station' else price // 10 * (2 if whole else 1)
                rule = 'station' if kind == 'station' else 'set' if whole else 'rent'
                money[me] -= rent
                money[1 - me] += rent
    return {'cells': cells, 'at': at, 'money': money, 'turn': me if kind == 'park' else 1 - me}, rule, top


def board(new):
    """The board game of Lecture 2: each touch shows the next requirement, the arrows lead on and back, the rules hold."""
    gamed(new(1280, 800), 'with motion')
    gamed(new(1280, 800, reduced_motion='reduce'), 'without motion')
    for width, height in ((390, 664), (750, 342)):
        held(new(width, height, has_touch=True, reduced_motion='reduce'), f'at {width}')


def held(v, size):
    """On a phone the dice stay under the finger: after the first touch nothing moves, and what they show is in sight."""
    where = """() => {
      const card = document.querySelector('.reveal').getBoundingClientRect(), one = q => document.querySelector(`.present ${q}`);
      const inside = e => (r => r.top > card.top - 1 && r.bottom < card.bottom + 1)(e.getBoundingClientRect());
      const dice = one('.dice').getBoundingClientRect(), shown = one('.effect') || one('.rule.on .pad');
      return [Math.round(dice.top + dice.height / 2), inside(one('.dice')) && inside(shown), Math.round(dice.left + dice.width / 2)];
    }"""
    for slide in ('s10', 's11'):
        v.page.goto('about:blank')
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/Lecture_02_Requirements_interactive.html#{slide}')
        v.page.wait_for_selector('body.ready')
        v.page.evaluate("document.querySelector('.present .dice').scrollIntoView({ block: 'end' })")
        rows = []
        for _ in range(5):
            y, _, x = v.page.evaluate(where)
            v.page.touchscreen.tap(x, y)
            v.page.wait_for_timeout(250)
            rows.append(v.page.evaluate(where)[:2])
        good = len({y for y, _ in rows}) == 1 and all(seen for _, seen in rows)
        v.check(f'{slide} {size}: the dice stay under the finger, what they show is in sight', good, rows)
    v.page.context.close()


def gamed(v, kind):
    """Plays the game of slide 10, then the one with the chat room on slide 11, and compares it with its rules."""
    game = "document.querySelector('.present [data-scene=board]')"
    still, moves = f"{game}?.getAttribute('aria-busy') === 'false'", kind == 'with motion'
    back, dice, on = (f'.present {x}' for x in ('.turn[data-way="-1"]', '.dice', '.turn[data-way="1"]'))
    ways, parts = ('click', 'Enter', 'Space'), ('at', 'money', 'turn', 'cells')

    def visit(slide):
        v.page.goto('about:blank')
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/Lecture_02_Requirements_interactive.html#{slide}')
        v.page.wait_for_selector('body.ready')

    def touch(button, go='click'):
        if go == 'click':
            v.page.click(button)
        else:
            v.page.focus(button)
            v.page.keyboard.press(go)
        first = v.page.evaluate(GAME)  # before anything has moved
        v.wait(still)
        return first, v.page.evaluate(GAME)

    def names(now, name, no, last):
        """The card, the sentence beside the board and both arrows belong to the same requirement."""
        around = [f'{name}{no - 1 or last}', f'{name}{no % last + 1}']
        return now['no'] == no and now['lit'] == [f'{name}{no}'] and now['arrows'] == around

    def seed():
        """The game as it begins, and its tosses."""
        begin, tosses, turn = v.page.evaluate(f'[{game}.dataset.start, {game}.dataset.tosses, +{game}.dataset.turn]')
        tosses = [[int(x) for x in toss.split(',')] for toss in tosses.split()]
        return [int(x) for x in begin.split()], tosses, turn

    visit('s10')
    states = []
    begin, tosses, first = seed()
    for step, rule in enumerate(('set', 'station', 'airport', 'chance'), 1):
        if not moves:
            v.page.click(f'.marks button:nth-child({step})')
        now = f"document.querySelector('.marks button:nth-child({step})').matches('[aria-current]')"
        v.wait(f"{now} && !{game}.matches('.still') && {game}.querySelector('.rule.on').dataset.rule === '{rule}'")
        v.wait(f'{still} || document.querySelectorAll(".marks .done").length > {step}')
        states.append(v.page.evaluate(GAME))
    v.wait(still)
    end = states[-1] = v.page.evaluate(GAME)
    good = end['at'] == [6, 17] and end['money'] == [439, 571] and names(end, 'FR', 4, 10)
    v.check(f'{kind}: every step plays its rule to the end', good, [end['at'], end['money'], end['lit']])
    flags, card = end['cells'], 1  # nobody has bought anything yet, and the last step turned the first card
    for no in range(5, 8 if moves else 12):
        before, k = states[-1], (no - 1) % 10
        if not k:  # after the last requirement the game begins again
            start = {'at': begin, 'money': [500, 500], 'turn': first, 'cells': flags}
            before, card = {**before, **start}, 0
        want, rule, card = turn(before, tosses[k], card)
        first_look, now = touch(dice, ways[no % 3])
        good = all(now[x] == want[x] for x in parts) and now['rule'] == rule and now['faces'] == tosses[k]
        shown = [now['faces'], now['at'], now['money'], now['rule'], rule]
        v.check(f'{kind}, {ways[no % 3]}: toss {no} follows its rule "{rule}"', good, shown)
        good = names(now, 'FR', k + 1, 10) and first_look['no'] == k + 1
        v.check(
            f'{kind}: toss {no} shows requirement {k + 1} at once', good, [first_look['no'], now['lit'], now['arrows']]
        )
        states.append(now)
        if k == 4:
            _, now = touch('.present .more')
            good = all(now[x] == states[-1][x] for x in (*parts, 'lit', 'arrows'))
            v.check(
                f'{kind}: a click on the sentence of requirement 5 plays it once more', good, [now['lit'], now['at']]
            )
    path = states[:10] if len(states) > 10 else states
    k = 0 if len(states) > 10 else len(states) - 1
    for button in [back] * (2 if moves else 11) + [on] * (1 if moves else 3):
        k = (k + (1 if button == on else -1)) % len(path)
        _, now = touch(button, ways[k % 3])
        good = all(now[x] == path[k][x] for x in (*parts, 'rule', 'lit', 'arrows', 'faces'))
        v.check(f'{kind}: the arrow leads to requirement {k + 1} as it was', good, [now['no'], now['at'], now['money']])
    v.page.click(on)  # somebody in a hurry
    v.page.click(on)
    v.wait(still)
    now, k = v.page.evaluate(GAME), k + 2
    good = now['no'] == k + 1 and (k >= len(path) or all(now[x] == path[k][x] for x in parts))
    v.check(f'{kind}: two quick touches lead two requirements on', good, [now['no'], k + 1, now['at'], now['money']])

    visit('s11')
    v.page.click('.marks button:last-child')
    v.wait(still)
    now = v.page.evaluate(GAME)
    v.check(
        f'{kind}: the steps show all three qualities', names(now, 'NFR', 3, 3), [now['no'], now['lit'], now['arrows']]
    )
    _, tosses, _ = seed()
    said = f"[...{game}.querySelectorAll('.rule.on text')].map(t => t.textContent).join(' | ')"
    late, card, start = [], 0, now
    for k in range(3, 8 if moves else 3 * len(tosses)):
        before = start
        _, now = touch(dice if k % 2 else on, ways[k % 3])
        words, kinds = v.page.evaluate(said), ('watch', 'turn', 'chat')
        want = before
        if k % 3 == 0:
            want, _, card = turn(before, tosses[k // 3], card)
            time = v.page.text_content('.present .watch .result')
            late += [] if time.endswith(' ms') and float(time.strip('< ms')) <= 1 else [time]
        good = all(now[x] == want[x] for x in parts) and now['rule'] == kinds[k % 3] and names(now, 'NFR', k % 3 + 1, 3)
        good = good and ('not your turn' in words or k % 3 != 1) and ('refused' in words or k % 3 != 2)
        v.check(f'{kind}: touch {k + 1} shows quality {k % 3 + 1}', good, [words, now['at'], now['money'], now['turn']])
        start = now
    v.check(f'{kind}: the token has its new square within a millisecond', len(late) <= (k + 1) // 10, late)
    before = v.page.evaluate(GAME)
    v.page.locator('.present .seat:not(.on)').click(force=True)
    word, now = v.page.text_content('.present .seat:not(.on) .state'), v.page.evaluate(GAME)
    good = all(now[x] == before[x] for x in parts) and word == 'not your turn' and now['rule'] == 'turn'
    v.check(f'{kind}: nobody tosses for the other player', good and names(now, 'NFR', 2, 3), [word, now['arrows']])
    _, now = touch(on)
    v.check(f'{kind}: from there the arrow leads to the next quality', names(now, 'NFR', 3, 3), now['lit'])
    before = now
    _, now = touch('.present .seat.on')
    good = now['turn'] != before['turn'] and now['rule'] == 'watch' and now['at'] != before['at']
    v.check(f'{kind}: the player whose turn it is tosses', good, [now['turn'], now['at'], now['rule']])
    why, field = '.present .why', '.present .chat input'
    lines = "[...document.querySelectorAll('.present .log p')].map(p => [p.textContent, p.childElementCount])"
    illegal = {
        '': 'the message is empty',
        '   ': 'the message is empty',
        'a' * 81: '81 letters, 80 are allowed',
        '<b>hi</b>': 'the sign < is not allowed',
        'a{b}': 'the sign { is not allowed',
        'see a/b': 'the sign / is not allowed',
    }
    before = v.page.evaluate(lines)
    for text, reason in illegal.items():
        v.page.fill(field, text)
        v.page.press(field, 'Enter')
        told, now = v.page.text_content(why), v.page.evaluate(lines)
        good = told == f'refused: {reason}' and now == before and reason in v.page.evaluate(said)
        good = good and names(v.page.evaluate(GAME), 'NFR', 3, 3)
        v.check(f'{kind}: the chat room refuses "{text[:9]}"', good, told)
    v.page.fill(field, 'Good toss!')
    v.page.press(field, 'Enter')
    told, now = v.page.text_content(why), v.page.evaluate(lines)
    v.check(f'{kind}: the chat room takes a fair message', not told and now == [*before, ['Good toss!', 0]], now[-1])
    touch(dice)
    v.check(f'{kind}: the message is still there after a toss', ['Good toss!', 0] in v.page.evaluate(lines))
    here = "[location.hash, document.querySelector('.marks [aria-current]').textContent]"
    before = v.page.evaluate(here)
    for key in ('p', 'Space', 'ArrowLeft', 'ArrowRight', 'Home', 'End'):
        v.page.press(field, key)
    now, told = v.page.evaluate(here), v.page.input_value(field)
    v.check(f'{kind}: who writes a message stays on the slide', now == before and told == 'p ', [now, told])


PLACED = """() => {
  const W = innerWidth, H = innerHeight, found = [], $ = q => document.querySelector(q), card = $('.reveal');
  const board = $('.present [data-scene=board]').getBoundingClientRect(), dice = $('.present .dice').getBoundingClientRect();
  if (card.scrollWidth > card.clientWidth + 1) found.push('the page scrolls sideways');
  if (document.scrollingElement.scrollHeight > H + 1) found.push('the window scrolls beside the page');
  if (board.left < 0 || board.top < 0 || board.right > W || board.bottom > H) found.push(`the board ends at ${board.right}, ${board.bottom}`);
  if (dice.height < 24) found.push(`the dice are ${dice.height} px high`);
  for (const q of ['header', '.kinds', '.present .beside', 'footer']) {
    const r = $(q).getBoundingClientRect();
    if (!r.width) continue; // a small square shows the board and the two buttons, nothing else
    if (Math.min(r.right, board.right) - Math.max(r.left, board.left) > 1 && Math.min(r.bottom, board.bottom) - Math.max(r.top, board.top) > 1) found.push(`${q} lies under the board`);
    if (r.left < 0 || r.right > W + 1) found.push(`${q} is cut off`);
    if (r.left > board.right && (r.bottom > H + 1 || q === '.present .beside' && r.height < 30)) found.push(`${q} has no room beside the board`);
  }
  for (const b of document.querySelectorAll('.kinds button')) {
    const r = b.getBoundingClientRect(), words = document.createRange();
    words.selectNodeContents(b.querySelector('b'));
    if (r.height < 24 || b.scrollWidth > b.clientWidth + 1 || words.getClientRects().length > 1) found.push(`"${b.textContent}" does not fit`);
  }
  return found;
}"""  # what of the page with the board game does not fit into the window


def alone(new):
    """The board game on a page of its own: it fits everywhere, also in a post, and plays like the one in the lecture."""
    for width, height in [
        *SCREENS,
        (1000, 800),
        (700, 600),
        (506, 506),
        (480, 480),
        (350, 350),
        (560, 315),
        (480, 270),
    ]:
        v = new(width, height)
        for name in ('functional', 'non-functional'):
            v.page.goto('about:blank')
            v.page.goto(f'{v.address.rsplit("/", 1)[0]}/game/#{name}')
            v.page.evaluate('document.fonts.ready')
            found = v.page.evaluate(PLACED)
            v.check(f'{name} fits at {width} by {height}', not found, found)
        v.page.context.close()
    tossed(new(1280, 800), 'by mouse')
    tossed(new(390, 844, has_touch=True, reduced_motion='reduce'), 'by finger')
    framed(new(760, 1400))


def tossed(v, way):
    """Plays both boards to the end and compares them with the rules; then the sentences, the two buttons and the chat room."""
    game = "document.querySelector('.present [data-scene=board]')"
    still, parts = f"{game}.getAttribute('aria-busy') === 'false'", ('at', 'money', 'turn', 'cells')

    def touch(button):
        (v.page.tap if way == 'by finger' else v.page.click)(button)
        v.wait(still)
        return v.page.evaluate(GAME)

    v.page.goto(f'{v.address.rsplit("/", 1)[0]}/game/')
    v.wait(still)
    now, card, states = v.page.evaluate(GAME), 0, []
    tosses = [[int(x) for x in toss.split(',')] for toss in v.page.evaluate(f'{game}.dataset.tosses').split()]
    for no, faces in enumerate(tosses, 1):
        want, rule, card = turn(now, faces, card)
        now = touch('.present .dice')
        good = all(now[x] == want[x] for x in parts) and now['rule'] == rule and now['lit'] == [f'FR{no}']
        v.check(f'{way}: toss {no} follows its rule "{rule}"', good, [now['rule'], now['at'], now['money'], now['lit']])
        states.append(now)
        if way == 'by mouse':  # the board stands beside the sentences
            seen = """() => {
              const box = document.querySelector('.present .beside').getBoundingClientRect(), r = document.querySelector('.present li.now').getBoundingClientRect();
              return r.top > box.top - 1 && r.bottom < box.bottom + 1;
            }"""
            v.check(f'{way}: the sentence of toss {no} is in sight', v.page.evaluate(seen))
        calls = v.page.evaluate("document.querySelector('#tab-non-functional').matches('.onward')")
        v.check(f'{way}: the other board calls only after the last rule ({no})', calls == (no == len(tosses)))
    now = touch('.present li:nth-child(3)')
    good = now['lit'] == ['FR3'] and all(now[x] == states[2][x] for x in parts)
    v.check(f'{way}: a click on a sentence plays its rule', good, [now['lit'], now['at'], now['money']])
    here = "[document.querySelector('.present').id, location.hash, document.activeElement.id]"
    if way == 'by mouse':
        v.page.focus('#tab-functional')
        for key, name in (('ArrowRight', 'non-functional'), ('ArrowLeft', 'functional'), ('End', 'non-functional')):
            v.page.keyboard.press(key)
            now = v.page.evaluate(here)
            v.check(
                f'{way}: {key} turns to the board "{name}"', now == [f'board-{name}', f'#{name}', f'tab-{name}'], now
            )
    else:
        v.page.tap('#tab-non-functional')
        v.check(
            f'{way}: a tap turns to the other board',
            v.page.evaluate(here)[:2] == ['board-non-functional', '#non-functional'],
        )
    for no, rule in enumerate(('watch', 'turn', 'chat'), 1):
        now = touch('.present .dice')
        v.check(
            f'{way}: touch {no} shows a quality',
            now['rule'] == rule and now['lit'] == [f'NFR{no}'],
            [now['rule'], now['lit']],
        )
    told(v, v.page, way)


def told(v, page, way):
    """Writes into the chat room of the board game, once with the Enter key and once with the button."""
    field, lines = '.present .chat input', "[...document.querySelectorAll('.present .log p')].map(p => p.textContent)"
    for go, text, why in (
        ('Enter', 'a<b', 'refused: the sign < is not allowed'),
        ('Enter', 'Good toss!', ''),
        ('Send', 'Your turn', ''),
    ):
        before = page.evaluate(lines)
        page.fill(field, text)
        page.press(field, 'Enter') if go == 'Enter' else page.click('.present .chat form button')
        now, said = page.evaluate(lines), page.text_content('.present .why')
        v.check(
            f'{way}: {go} sends "{text}" once',
            said == why and now == before + ([] if why else [text]),
            [said, now[-2:]],
        )


def framed(v):
    """A frame that another page draws around the game, as X does in a post: it allows scripts, but no forms."""
    site, rules = v.address.rsplit('/', 1)[0], 'allow-popups allow-same-origin allow-scripts'
    v.page.context.route(
        'https://pivezhan.github.io/**', lambda r: r.fulfill(body='the course', content_type='text/html')
    )
    sizes = ((480, 480), (700, 800))
    v.page.set_content(
        ''.join(f'<iframe sandbox="{rules}" src="{site}/game/" width="{w}" height="{h}"></iframe>' for w, h in sizes)
    )
    for (width, _), frame in zip(sizes, v.page.frames[1:]):
        frame.wait_for_selector('.present .dice')
        for name, first in (('functional', 'FR'), ('non-functional', 'NFR')):
            frame.click(f'#tab-{name}')
            for no in (1, 2):
                frame.click('.present .dice')
                frame.wait_for_function(
                    "document.querySelector('.present [data-scene=board]').getAttribute('aria-busy') === 'false'"
                )
                now = frame.evaluate(GAME)
                good = (
                    now['arrows'] == [f'{first}{(no - 2) % (10 if first == "FR" else 3) + 1}', f'{first}{no + 1}']
                    and now['no'] == no
                )
                v.check(f'in a frame of {width}: toss {no} shows {first}{no}', good, [now['no'], now['arrows']])
    told(v, frame, 'in a frame')
    with v.page.expect_popup() as course:
        frame.click('footer a')
    course.value.wait_for_url('https://pivezhan.github.io/csc4110/')
    v.check('in a frame: the link opens the course in a tab of its own', v.page.frames[-1].url.startswith(site))


def scenes(new):
    """The drawings that play: the trip to Chicago, the two maps, the house plan and the ten swings."""
    played(new(1280, 800), 'with motion', 5000)
    played(new(1280, 800, reduced_motion='reduce'), 'without motion', 300)


def played(v, kind, pause):
    """Drives the cars, walks through the house, and looks where they end after a pause."""

    def visit(deck, slide, jump=True):
        v.page.goto('about:blank')
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck}_interactive.html#{slide}')
        v.page.wait_for_selector('body.ready')
        if jump:
            v.page.click('.marks button:last-child')
            v.page.wait_for_timeout(min(pause, 1800))  # the last step plays, too

    trip = """name => {
      const map = document.querySelector('.present [data-scene=trip]'), road = map.querySelector(`path[data-route=${name}]`);
      const end = road.getPointAtLength(road.getTotalLength()), { min, mi } = road.dataset;
      const [x, y] = map.querySelector('.car').getAttribute('transform').match(/[-.\\d]+/g).map(Number);
      return {
        there: Math.hypot(end.x - x, end.y - y) < 1,
        meter: map.querySelector('.meter text').textContent,
        want: `${Math.floor(min / 60)} h ${String(min % 60).padStart(2, '0')} min · ${mi} mi`,
        on: [...document.querySelectorAll('.present .pick.on')].map(b => b.dataset.route).join(),
      };
    }"""
    visit('Lecture_03_Lifecycle', 's02', jump=False)
    covered = """() => { // names of towns under the car
      const map = document.querySelector('.present [data-scene=trip]'), car = map.querySelector('.car image').getBoundingClientRect();
      const under = r => r.left < car.right - 1 && r.right > car.left + 1 && r.top < car.bottom - 1 && r.bottom > car.top + 1;
      return [...map.querySelectorAll('text')].filter(t => t.textContent && under(t.getBoundingClientRect())).map(t => t.textContent);
    }"""
    start = v.page.evaluate(covered)
    v.page.click('.marks button:last-child')
    v.page.wait_for_timeout(min(pause, 1800))
    v.check(f'{kind}: the parked car lies on no name', not start and not v.page.evaluate(covered), start)
    for name in ('fast', 'toll', 'south'):
        v.page.click(f'.present .pick[data-route={name}]')
        v.page.wait_for_timeout(pause)
        found = v.page.evaluate(trip, name)
        good = found['there'] and found['on'] == name and found['meter'] == found['want']
        v.check(f'{kind}: the car drives the route {name}', good, found)
    for k, name in ((2, 'fast'), (1, 'west'), (3, 'fast')):
        v.page.locator('.present li.shows').nth(k - 1).click(position={'x': 40, 'y': 10})
        v.page.wait_for_timeout(pause)
        there = v.page.evaluate(trip, name)['there']
        v.check(f'{kind}: sentence {k} of the trip sends the car along the route {name}', there)
    town = """k => {
      const map = document.querySelectorAll('.present [data-scene=town] .drive')[k];
      const road = map.querySelector('.way'), car = map.querySelector('.car'), end = road.getPointAtLength(road.getTotalLength());
      const [x, y] = car.getAttribute('transform').match(/[-.\\d]+/g).map(Number);
      return { far: Math.round(Math.hypot(end.x - x, end.y - y)), wet: car.matches('.wet') };
    }"""
    drives = [
        ('Lecture_05_UML', 's06', 'over the bridge', 0, 0),
        ('Lecture_05_UML', 's06', 'into the river', 1, 1),
        ('Lecture_03_Lifecycle', 's27', 'from model to model', 0, 2),
    ]
    for deck, slide, name, k, line in drives:
        if not k:
            visit(deck, slide)
            v.page.wait_for_timeout(min(pause, 2200))
        for go in ('its step', 'click', 'its sentence'):
            if go != 'its step':
                what, n, spot = ('.drive', k, None) if go == 'click' else ('li.shows', line, {'x': 40, 'y': 10})
                v.page.locator(f'.present {what}').nth(n).click(position=spot)
                v.page.wait_for_timeout(min(pause, 4000))
            found = v.page.evaluate(town, k)
            v.check(f'{kind}, {go}: a car drives {name}', found['far'] == 0 and found['wet'] == bool(k), found)
    house = """name => {
      const plan = document.querySelector('.present [data-scene=house]'), { spots, metre } = JSON.parse(plan.dataset.plan);
      const room = plan.querySelector(`[data-room="${name}"]`), [x0, y0, x1, y1] = room.dataset.walls.split(',').map(Number);
      const [x, y] = plan.querySelector('.walker').getAttribute('transform').match(/[-.\\d]+/g).map(Number);
      const say = v => `${+(v / metre).toFixed(1)} m`;
      return {
        far: Math.round(Math.hypot(spots[name][0] - x, spots[name][1] - y)),
        on: [...plan.querySelectorAll('[aria-pressed=true]')].map(r => r.dataset.room).join(),
        lines: [...plan.querySelectorAll('.size text')].map(t => t.textContent),
        want: [say(x1 - x0), say(y1 - y0)],
      };
    }"""
    door = """() => {
      const plan = document.querySelector('.present [data-scene=house]'), { spots } = JSON.parse(plan.dataset.plan);
      const [x, y] = plan.querySelector('.walker').getAttribute('transform').match(/[-.\\d]+/g).map(Number);
      return Math.hypot(spots.out[0] - x, spots.out[1] - y) < 1 && !plan.querySelector('[aria-pressed=true]');
    }"""
    ways = [
        ('a jump to the end', 'bed 4'),
        ('its steps', 'bed 4'),
        ('its sentence', 'bed 4'),
        ('click', 'garage'),
        ('Enter', 'study'),
        ('Space', 'deck'),
    ]
    for go, name in ways:
        room = f'.present [data-room="{name}"]'
        if go == 'a jump to the end':
            visit('Lecture_06_Architecture', 's03')
        elif go == 'its steps':
            visit('Lecture_06_Architecture', 's03', jump=False)
            v.page.wait_for_timeout(min(pause, 1700))  # the size of the whole house comes first
        elif go == 'its sentence':
            v.page.click('.present [data-room="bath"]')
            v.page.wait_for_timeout(min(pause, 900))
            v.page.locator('.present li.shows').first.click(position={'x': 40, 'y': 10})
            v.page.wait_for_timeout(200)
            if kind == 'with motion':
                v.check('the first sentence begins at the front door', v.page.evaluate(door))
            v.page.wait_for_timeout(min(pause, 1500))
        elif go == 'click':
            v.page.click('.present [data-room="bath"]')
            v.page.wait_for_timeout(min(pause, 900))  # on the way to the bath somebody picks another room
            v.page.click(room)
            ring = v.page.evaluate('getComputedStyle(document.activeElement).outlineStyle')
            v.check(f'{kind}: a click with the mouse leaves no ring', ring == 'none', ring)
        else:
            v.page.focus(room)
            v.page.keyboard.press(go)
        v.page.wait_for_timeout(min(pause, 3700))
        found = v.page.evaluate(house, name)
        good = found['far'] == 0 and found['on'] == name and found['lines'] == found['want']
        v.check(f'{kind}, {go}: somebody walks to the {name}, and the lines measure it', good, found)
    v.page.keyboard.press('Enter')
    v.page.wait_for_timeout(min(pause, 800))
    found = v.page.evaluate(house, 'deck')
    good = not found['on'] and found['lines'] == ['25 m', '13.7 m']
    v.check(f'{kind}, Enter again: the lines measure the whole house', good, found)
    year = """[...document.querySelectorAll('.present .year')].filter(y => getComputedStyle(y).opacity === '1')
      .map(y => y.querySelector('image').href.baseVal.match(/house-(\\w+)/)[1]).join()"""
    looks = []
    for _ in range(4):
        v.page.click('.present .years')
        v.page.wait_for_timeout(min(pause, 900))
        looks.append(v.page.evaluate(year))
    good = looks == ['long', 'rebuilt', 'grown', 'long']
    v.check(f'{kind}: every click changes the house', good, looks)
    visit('Lecture_02_Requirements', 's06')
    swings = v.page.evaluate("""[...document.querySelectorAll('.present .swings figure')]
      .filter(f => getComputedStyle(f).opacity > .9 && f.offsetWidth > 120).length""")
    v.check(f'{kind}: ten swings', swings == 10, swings)


def keys(new):
    """Everything also works without a mouse, and with animations turned off."""
    v = new()
    v.open()
    v.page.evaluate("document.querySelector(`.place[data-id='scrum'] .bead`).focus({ focusVisible: true })")
    v.page.keyboard.press('ArrowRight')
    v.check(
        'the arrow moves along the line',
        v.page.evaluate("document.activeElement.closest('.place').dataset.id") == 'uml',
    )
    v.page.keyboard.press('Enter')
    v.lecture()
    v.at('Enter opens the lecture', '#uml')
    v.page.keyboard.press('Escape')
    v.wait('location.hash === "#home"')
    v.rest()
    v.check(
        'the focus is back on its picture',
        v.page.evaluate("document.activeElement.closest('.place')?.dataset.id") == 'uml',
    )
    v.tab('readings')
    v.page.evaluate("document.querySelector('.tome').focus({ focusVisible: true })")
    v.page.keyboard.press('ArrowRight')
    v.page.keyboard.press('Enter')
    v.page.wait_for_timeout(600)
    v.at('Enter opens a book', '#read-requirements')
    v.page.keyboard.press('ArrowRight')
    v.page.wait_for_timeout(800)
    v.at('the arrow turns the page', '#read-lifecycle')
    v.open('work-uml')
    v.page.focus('#work-uml [role=tab]')
    v.page.keyboard.press('ArrowRight')
    second = v.page.locator('#work-uml [role=tab]').nth(1)
    v.check('the arrow leads to the next step', second.get_attribute('aria-selected') == 'true')
    v.page.focus('#work-uml [role=tabpanel]:not([hidden]) .draw')
    v.page.keyboard.press('Enter')
    v.check('Enter shows a diagram large', v.page.is_visible('.magnified svg'))
    v.page.keyboard.press('Escape')
    v.page.wait_for_timeout(300)
    v.check('Escape closes it', not v.page.is_visible('.magnified'))
    v.at('and only it', '#work-uml')
    v.check('the focus is back on it', v.page.evaluate("document.activeElement.matches('.draw')"))
    for view, stop in (('read-solid', 'solid'), ('work-patterns', 'patterns'), ('about', None), ('ai', None)):
        v.open()
        v.page.evaluate('address => { location.hash = address }', view)
        v.page.wait_for_timeout(700)
        v.check(f'the heading of {view} has the focus', v.focus() == 'H2', v.focus())
        v.page.keyboard.press('Escape')
        v.page.wait_for_timeout(900)
        v.check('and its picture has it afterwards', not stop or v.focus() == stop, v.focus())
    for tab, view in (('readings', 'read-solid'), ('assignments', 'work-patterns'), ('lectures', 'uml')):
        v.open(tab)
        v.page.evaluate('address => { location.hash = address }', view)
        v.page.wait_for_timeout(1500)
        v.page.go_back()
        v.page.wait_for_timeout(1200)
        v.check(f'Back to {tab} keeps the place', v.focus() == view.split('-')[-1], v.focus())
    v = new(1440, 560)
    v.open('work-uml')
    v.page.locator('#work-uml [role=tab]').nth(3).click()
    v.page.focus('#work-uml [role=tabpanel]:not([hidden]) pre')
    v.page.keyboard.press('ArrowDown')
    v.page.wait_for_timeout(500)
    v.at('the arrow stays in the code', '#work-uml')
    if v.engine != 'webkit':  # its test build scrolls nothing with the arrows, not even a plain page
        v.check('and scrolls it', v.page.evaluate('document.activeElement.scrollTop') > 0)
    v = new(320, 568)
    v.open('about')
    v.wait("document.activeElement.tagName === 'H2'")
    v.page.keyboard.press('ArrowDown')
    v.page.wait_for_timeout(500)
    if v.engine != 'webkit':
        v.check('the arrow scrolls the note', v.page.evaluate("document.querySelector('.note').scrollTop") > 0)
    v = new()
    v.open()
    x, y, _ = v.spot('scrum')
    v.page.mouse.move(x, y)
    v.page.mouse.down()
    v.page.mouse.move(x + 60, y, steps=4)
    v.page.mouse.move(x + 60, 20, steps=4)  # let go outside of the timeline
    v.page.mouse.up()
    v.page.evaluate("document.querySelector(`.place[data-id='scrum'] .bead`).focus({ focusVisible: true })")
    v.page.keyboard.press('Enter')
    v.page.wait_for_timeout(700)
    v.at('Enter works after a drag', '#scrum')
    v = new(reduced_motion='reduce')
    v.open()
    v.click('scrum')
    v.lecture()
    v.at('it works without motion', '#scrum')
    run = "for (const b of [1, 2, 3, 4, 5].flatMap(() => [...document.querySelectorAll('.list button')])) b.click()"
    v.inside(run)  # like a held arrow key; Safari allows 100 new addresses in ten seconds
    v.page.wait_for_timeout(11000)
    v.inside("document.querySelectorAll('.list button')[6].click()")
    v.page.wait_for_timeout(400)
    v.at('after a run through all slides the address is right again', '#scrum-s07')


def touch(new):
    """Phones and tablets."""
    for width, height in ((390, 844), (820, 1180)):
        v = new(width, height, has_touch=True)
        v.open()
        for stop in ('debugging', 'introduction'):
            v.page.touchscreen.tap(*v.spot(stop)[:2])
            v.lecture()
            v.at(f'a tap opens {stop}', f'#{stop}')
            v.home()
            v.at('Home leads back', '#home')
        v.tab('readings')
        x, y = v.page.evaluate(
            "(() => { const r = document.querySelector('.shelf li:nth-child(5) .tome').getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()"
        )
        v.page.touchscreen.tap(x, y)
        v.page.wait_for_timeout(600)
        v.check('a tap opens a book', v.hash().startswith('#read-'), v.hash())
        v.tab('projects')
        team = v.page.evaluate("document.querySelector('.teams .place:nth-child(5)')?.dataset.id")
        if team:
            v.page.touchscreen.tap(*v.spot(team)[:2])
            v.page.wait_for_timeout(600)
            v.at('a tap opens a project', f'#{team}')
            v.home()
        for view in ('home', 'readings', 'read-patterns', 'work-uml', *([team] if team else [])):
            v.open(view)
            for size in ((height, width), (width, height)):
                v.page.set_viewport_size({'width': size[0], 'height': size[1]})
                v.rest()
                found = v.page.evaluate(LOOK)
                v.check(f'{view} fits after a turn to {size[0]}x{size[1]}', not found, found)

    for size, view, paper in (
        ((844, 390), 'ai', '.note'),
        ((360, 640), 'about', '.note'),
        ((390, 664), 'read-patterns', '.open'),
        ((390, 664), 'work-uml', '.part:not([hidden])'),
    ):
        v = new(*size, has_touch=True)
        v.open(view)
        if view == 'work-uml':
            v.page.locator('#work-uml [role=tab]').nth(3).click()
        paper = f'.view.on {paper}'
        more = f"document.querySelector('{paper}').matches('.longer')"
        v.check(f'{view} fades while more follows', v.page.evaluate(more))
        v.page.evaluate(f"document.querySelector('{paper}').scrollTop = 1e4")
        v.page.wait_for_timeout(200)
        v.check(f'{view} does not fade at its end', not v.page.evaluate(more))
    for width, height in ((375, 553), (320, 568), (390, 844)):
        v = new(width, height, has_touch=True, is_mobile=True)
        for view in ('home', 'lectures', 'assignments', 'readings', 'projects'):
            v.open(view)
            fingered(v, f'{width}x{height} {view}')
        v.page.context.close()

    v = new(390, 844, has_touch=True)
    v.open('uml-s48')
    v.lecture()
    v.inside("document.querySelector('.marks button:last-child')?.click()")
    v.page.wait_for_timeout(700)
    drawing = '.present svg.on-phone'  # the second arrangement of a wide drawing, the one that a phone shows
    x, y, small = v.middle(drawing)
    v.page.touchscreen.tap(x, y)
    v.page.wait_for_timeout(700)
    left, _, large = v.middle(drawing)
    v.check('a tap makes a drawing large enough to read', large > 2 * small, f'{small:.0f} to {large:.0f}')
    v.check('the way on stays in sight', v.page.frames[-1].is_visible('.next'))
    if v.engine == 'chromium':
        v.swipe(300, 200, y)
        v.check('a finger moves it', abs(v.middle(drawing)[0] - left + 100) < 12, v.middle(drawing)[0] - left)
    v.page.touchscreen.tap(x, y)
    v.page.wait_for_timeout(700)
    v.check('the next tap makes it small again', abs(v.middle(drawing)[2] - small) < 1, v.middle(drawing)[2])
    v.page.wait_for_timeout(300)
    steps = v.inside("Math.min(...[...document.querySelectorAll('.marks button')].map(b => b.offsetWidth))")
    v.check('the steps are wide enough for a finger', steps >= 24, steps)
    if v.engine == 'chromium':
        v.swipe(320, 60, y)
        v.at('a swipe leads to the next slide', '#uml-s49')
        v.swipe(60, 320, y)
        v.at('and back', '#uml-s48')


def fingered(v, where):
    """A finger that slides over the pictures reads the name of the one it touches, and two fingers enlarge the page."""
    how = v.page.evaluate("getComputedStyle(document.querySelector('#semester')).touchAction")
    v.check(f'{where}: two fingers enlarge the page', how == 'pinch-zoom', how)
    if v.engine != 'chromium':  # only there a test has fingers
        return
    spots = v.page.evaluate("""() => [...document.querySelectorAll('.place .pic, .tome')].map(e => {
        const r = e.getBoundingClientRect(), there = e.checkVisibility({ opacityProperty: true, visibilityProperty: true });
        return there && r.width > 8 && [r.x + r.width / 2, r.y + r.height / 2];
    }).filter(Boolean)""")
    under = """([x, y]) => {
        const e = document.elementFromPoint(x, y)?.closest('[data-id]'), name = e?.dataset.title || e?.querySelector('.front b').textContent;
        const seen = [...document.querySelectorAll('.say :is(b, i), .extra a')].filter(q => q.checkVisibility({ opacityProperty: true }) && q.innerText);
        return [name, seen.filter(q => q.closest('.say')).map(q => q.innerText).join(' '), seen.some(q => q.closest('.extra'))];
    }"""
    finger, silent = v.page.context.new_cdp_session(v.page), []
    touch = lambda kind, *at: finger.send(  # noqa: E731
        'Input.dispatchTouchEvent', {'type': kind, 'touchPoints': [{'x': x, 'y': y} for x, y in at]}
    )
    here = spots[0]
    touch('touchStart', here)
    for to in spots[4::6]:
        for k in range(1, 7):
            touch('touchMove', [here[0] + (to[0] - here[0]) * k / 6, here[1] + (to[1] - here[1]) * k / 6])
            v.page.wait_for_timeout(16)
        here = to
        v.page.wait_for_timeout(350)
        name, said, links = v.page.evaluate(under, here)
        if not name:  # the picture had moved aside, and is on its way back
            v.page.wait_for_timeout(700)
            name, said, links = v.page.evaluate(under, here)
        if not name or name not in said or (links and v.page.viewport_size['height'] < 600):
            silent.append([name, said, links])
    touch('touchEnd')
    v.check(f'{where}: a finger reads the name of what it touches', not silent, silent)
    v.page.wait_for_timeout(1000)
    v.rest()
    v.check(f'{where}: afterwards the names go', not v.caption(), v.caption())
    x, y = spots[len(spots) // 2]
    finger.send('Input.synthesizePinchGesture', {'x': x, 'y': y, 'scaleFactor': 2, 'gestureSourceType': 'touch'})
    scale = v.page.evaluate('visualViewport.scale')
    v.check(f'{where}: a pinch enlarges it', scale > 1.5, scale)
    v.page.wait_for_timeout(1000)
    v.rest()
    v.check(f'{where}: and leaves no picture large', not v.caption(), v.caption())
    at = v.page.evaluate('[visualViewport.offsetLeft, visualViewport.offsetTop]')
    pull = {'x': 90, 'y': 120, 'xDistance': -40 if at[0] < 60 else 40, 'yDistance': -40 if at[1] < 60 else 40}
    finger.send('Input.synthesizeScrollGesture', {**pull, 'gestureSourceType': 'touch'})
    v.page.wait_for_timeout(200)
    to = v.page.evaluate('[visualViewport.offsetLeft, visualViewport.offsetTop]')
    v.check(f'{where}: then one finger moves it', to != at and not v.caption(), f'{at} to {to} {v.caption()}')


def sizes(new, part=0, parts=1):
    """Every view on every screen: nothing scrolls and nothing is cut off, from a small phone to a large screen."""
    button = """() => { // as if every team showed its repository
        const like = document.querySelector('.leaf .go').cloneNode(true);
        like.firstChild.textContent = 'Repository';
        for (const foot of document.querySelectorAll('.foot')) if (!foot.querySelector('.go')) foot.prepend(like.cloneNode(true));
    }"""
    for width, height in SCREENS[part::parts]:
        v = new(width, height, has_touch=width < 900, reduced_motion='reduce')
        v.open()
        views = v.page.evaluate("[...document.querySelectorAll('.tabs a, .view')].map(e => e.id || e.hash.slice(1))")
        projects = [x for x in views if x.startswith('project-')]
        for i, view in enumerate(['home', *views, *projects]):
            if i == len(views) + 1:
                v.page.evaluate(button)
            if i % 9 == 0 and i <= len(views):
                v.open(view)  # like somebody who follows a link
            else:
                v.page.evaluate('address => { location.hash = address }', view)
                v.rest()
            found = v.page.evaluate(LOOK)
            v.check(f'{width}x{height} {view} fits', not found, found)
            steps = v.page.locator(f'#{view}.view.on [role=tab]')
            for k in range(steps.count() if view.startswith('work-') else 0):
                steps.nth(k).click()
                found = v.page.evaluate(STEP, 11 if width > 760 else 9) + v.page.evaluate(LOOK)
                v.check(f'{width}x{height} {view} step {k + 1} is whole', not found, found)
        v.page.context.close()
    for width, height in ((375, 553), (360, 560), (568, 320))[part::parts]:
        v = new(width, height, has_touch=True, reduced_motion='reduce')
        v.open('readings')
        found = v.page.evaluate(LOOK) + v.page.evaluate(LETTERS)
        v.check(
            f'{width}x{height} every book has its title, and its author in letters that one can read, or none',
            not found,
            found,
        )
        for view in ('lectures', 'assignments'):
            v.open(view)
            found = v.page.evaluate(LETTERS)
            v.check(f'{width}x{height} {view}: names and dates are large enough', not found, found)


def player(new):
    """A lecture on its own page: steps, zoom, the slide list and the way home."""
    v = new(1280, 800)
    slide = lambda: v.page.evaluate(  # noqa: E731
        "[document.querySelector('.present').id, document.querySelectorAll('.marks .done').length, document.querySelectorAll('.marks > *').length]"
    )

    def visit(deck, slide):
        v.page.goto('about:blank')
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck}_interactive.html#{slide}')
        v.page.wait_for_selector('body.ready')

    visit('Lecture_02_Requirements', 's02')
    done = slide()[1]
    v.page.wait_for_timeout(2600)
    v.check('a slide builds itself', slide()[1] > done, slide())
    v.page.keyboard.press('ArrowRight')
    v.page.wait_for_timeout(200)
    v.check('the arrow completes the slide first', slide()[0] == 's02' and slide()[1] == slide()[2], slide())
    v.page.keyboard.press('ArrowRight')
    v.page.wait_for_timeout(200)
    v.check('then it leads to the next one', slide()[0] == 's03', slide())
    visit('Lecture_02_Requirements', 's02')
    v.page.click('.marks button:last-child')
    drawing = v.page.locator('.present svg.fig').first.bounding_box()
    v.page.mouse.click(drawing['x'] + drawing['width'] * 0.15, drawing['y'] + drawing['height'] * 0.95)
    v.page.wait_for_timeout(600)
    zoomed = "document.body.classList.contains('zoomed')"
    v.check('a click zooms into the drawing', v.page.evaluate(zoomed))
    v.page.keyboard.press('Escape')
    v.page.wait_for_timeout(600)
    v.check('Escape zooms out', not v.page.evaluate(zoomed))
    v.page.locator('.present li.fragment').nth(1).hover()
    v.page.wait_for_timeout(300)
    v.check('a sentence lights its part of the drawing', v.page.locator('.lit').count() > 0)
    visit('Lecture_24_Professional-Responsibility', 's04')
    v.page.click('.marks button:last-child')
    v.page.wait_for_timeout(700)
    photos = v.page.locator('.present [data-z]')
    for i in range(photos.count()):  # from one photo straight to the next, before that one has loaded
        photos.nth(i).hover()
        v.page.wait_for_timeout(60)
    if v.page.evaluate("!!document.createElement('canvas').getContext('webgl')"):
        v.wait("document.querySelector('canvas')?.style.opacity === '1'")
        at = v.page.evaluate("Math.round(document.querySelector('canvas').getBoundingClientRect().x)")
        v.check('the photo under the pointer leans', abs(at - photos.last.bounding_box()['x']) < 2, at)
        v.page.evaluate(
            "document.querySelector('canvas').getContext('webgl').getExtension('WEBGL_lose_context').loseContext()"
        )
        v.page.mouse.move(5, 300)
        v.page.wait_for_timeout(300)
        photos.first.hover()
        v.wait("document.querySelector('canvas')?.style.opacity === '1'")
        lost = v.page.evaluate("document.querySelector('canvas').getContext('webgl').isContextLost()")
        v.check('photos lean again after the browser took the canvas away', not lost)
    visit('Lecture_16_Debugging', 's05')
    v.page.evaluate("document.querySelector('.marks button:last-child')?.click()")
    text = v.page.locator('.present textarea')
    text.focus()
    before = text.input_value()
    v.page.keyboard.press('Tab')
    v.check('Tab indents the code', len(text.input_value()) == len(before) + 4)
    v.page.keyboard.press('Shift+Tab')
    v.check('Shift and Tab leave the editor', v.page.evaluate('document.activeElement.tagName') != 'TEXTAREA')
    v.check('it says how to leave it', 'Esc' in v.page.inner_text('.present .console .th'))
    visit('Lecture_07_Design_Patterns', 's08')
    v.page.keyboard.press('End')
    v.page.wait_for_timeout(200)
    v.page.click('.marks button:last-child')
    v.page.click('.next')
    v.page.wait_for_url('**/Lecture_08*')
    v.check('the last slide leads to the next lecture', True)
    v.page.click('.top .home')
    v.page.wait_for_url('**/index.html*')
    v.check('Home leads to the timeline', True)
    visit('Lecture_09_Testing', 's01')
    v.page.click('.present a[href="../index.html#ai"]')
    v.page.wait_for_url('**/index.html#ai')
    v.wait("document.activeElement.textContent === 'AI-use statement'")
    v.check('the first slide leads to the AI-use statement', True)
    v.open('testing')
    v.lecture()
    v.page.frames[-1].click('.present a[href="../index.html#ai"]')
    v.wait('location.hash === "#ai" && document.activeElement.textContent === "AI-use statement"')
    v.check('so does the first slide on the page', True)
    v.open('testing')
    v.lecture()
    if v.inside('document.fullscreenEnabled'):
        v.page.frames[-1].click('.full')
        v.page.wait_for_timeout(500)
        v.check('there is a way home in full screen, too', v.page.frames[-1].is_visible('.top .home'))
        v.page.frames[-1].click('.top .home')
        v.wait('location.hash === "#home" && !document.fullscreenElement')


def bullets(new):
    """Every point of a list has one sign in front of it: a bullet, or its number."""
    for width, height in ((390, 844), (1280, 720)):
        v = new(width, height, reduced_motion='reduce')
        for deck in sorted((DOCS / 'lectures').glob('*.html')):
            v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck.name}')
            v.page.wait_for_selector('body.ready')
            found = v.page.evaluate("""() => [...document.querySelectorAll('.slides li')].filter(point => {
              const own = getComputedStyle(point).listStyleType !== 'none'; // the sign of the browser
              const ours = getComputedStyle(point, '::before').content === '"\u2022"';
              return point.parentElement.matches('ol') ? !own || ours : own || !ours;
            }).map(point => point.closest('section').id + ' ' + point.textContent.trim().slice(0, 30))""")
            v.check(f'{deck.name[:10]} at {width}: one sign per point', not found, found[:4])


def plain(new):
    """Without JavaScript the page is one long list, and its tabs and pictures still lead somewhere."""
    v = new(java_script_enabled=False)
    v.page.goto(v.address)
    for tab in ('lectures', 'assignments', 'readings', 'projects'):
        v.page.click(f'.tabs [data-tab={tab}]')
        v.page.wait_for_timeout(300)
        top = v.page.locator(f'noscript:has(#{tab}) + *').bounding_box()['y']
        v.check(f'{tab} leads to its part of the page', 40 < top < 120, top)
    v.page.click(".place[data-id='testing'] .bead")
    v.page.wait_for_url('**/Lecture_09*')
    v.check('a picture leads to its lecture', True)


def rules():
    """axe-core, which checks the rules of WCAG 2.2 A and AA."""
    with urllib.request.urlopen(AXE, timeout=60) as reply:
        axe = reply.read()
    assert hashlib.sha256(axe).hexdigest() == AXE_SHA256, 'axe-core is not the file it should be'
    return axe.decode()


BROKEN = """axe.run(document, { iframes: false, runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] })
  .then(r => r.violations.map(v => `${v.id}: ${v.nodes[0].html.slice(0, 90)}`))"""


def access(new):
    """Everybody can use the page."""
    axe = rules()
    for width, height in ((1440, 789), (390, 844)):
        v = new(width, height, reduced_motion='reduce')
        v.open()
        for view in (
            '',
            'lectures',
            'assignments',
            'readings',
            'projects',
            'read-scrum',
            'work-version-control',
            'work-uml',
            'work-patterns',
            'about',
            'ai',
            *v.page.evaluate("[...document.querySelectorAll('.teams .place')].slice(0, 3).map(p => p.dataset.id)"),
        ):
            v.open(view)
            v.page.evaluate(axe)
            found = v.page.evaluate(BROKEN)
            v.check(f'{view or "home"} at {width} keeps the rules', not found, found)
        for name in ('functional', 'non-functional'):
            v.page.goto('about:blank')
            v.page.goto(f'{v.address.rsplit("/", 1)[0]}/game/#{name}')
            v.page.evaluate(axe)
            found = v.page.evaluate(BROKEN)
            v.check(f'the board game, {name}, at {width} keeps the rules', not found, found)


def slides(new, part=0, parts=1, size=(1280, 720)):
    """Everybody can use the lectures: every slide of all of them."""
    axe = rules()
    v = new(*size, reduced_motion='reduce')
    for deck in sorted((DOCS / 'lectures').glob('*.html'))[part::parts]:
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck.name}')
        v.page.wait_for_selector('body.ready')
        v.page.evaluate(axe)
        for slide in v.page.evaluate("[...document.querySelectorAll('.slides > section')].map(s => s.id)"):
            v.page.evaluate('address => { location.hash = address }', slide)
            v.wait(f"document.querySelector('.present').id === '{slide}'")
            found = v.page.evaluate(BROKEN)
            v.check(f'{deck.name[:10]} {slide} keeps the rules', not found, found)


READ = """(least) => { // each slide on a phone, with all its steps: words too small to read, words out of reach, slides without any
  const found = [], card = document.querySelector('.reveal'), plane = document.querySelector('.slides'), range = document.createRange();
  const shown = e => { for (; e !== plane; e = e.parentElement) { const c = getComputedStyle(e); if (c.display === 'none' || c.visibility === 'hidden' || +c.opacity < .05) return false; } return true; };
  [...plane.children].forEach((slide, i) => {
    document.querySelectorAll('.list button')[i].click();
    const k = plane.getBoundingClientRect().width / plane.offsetWidth, b = card.getBoundingClientRect(), wrong = new Set();
    const walk = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
    let words = 0;
    while (walk.nextNode()) {
      const e = walk.currentNode.parentElement;
      if (!walk.currentNode.data.trim() || e.closest('style, h2, .who, .pywin') || !shown(e)) continue; // a portrait may hold two initials
      range.selectNodeContents(walk.currentNode);
      const r = range.getBoundingClientRect(), m = e.closest('text, foreignObject')?.getScreenCTM();
      if (!r.width || !r.height) continue;
      words++;
      const size = parseFloat(getComputedStyle(e).fontSize) * (m ? Math.hypot(m.b, m.d) : k);
      if (size < least - .05) wrong.add(`${size.toFixed(1)} px`);
      if (!e.closest('.pan, .term, pre') && (r.left < b.left - 1 || r.right > b.right + 1)) wrong.add('beside the window: ' + walk.currentNode.data.trim().slice(0, 30));
      if (r.bottom - b.top + card.scrollTop > card.scrollHeight + 1) wrong.add('below the end: ' + walk.currentNode.data.trim().slice(0, 30));
      if (e.closest('td, th')) for (const w of walk.currentNode.data.matchAll(/[\\p{L}\\d]+/gu)) {
        range.setStart(walk.currentNode, w.index);
        range.setEnd(walk.currentNode, w.index + w[0].length);
        if (range.getClientRects().length > 1) wrong.add('a word in two pieces: ' + w[0]);
      }
    }
    if (!words && !slide.querySelector('img, image, .pywin')) wrong.add('empty');
    for (const d of slide.querySelectorAll('svg.on-wide')) if (!d.nextElementSibling || shown(d) === shown(d.nextElementSibling)) wrong.add('one drawing twice, or not at all');
    for (const d of slide.querySelectorAll('svg.fig:not(.on-wide, .on-phone, [data-scene=board]) image')) if (!d.getBoundingClientRect().width) wrong.add('a picture is missing: ' + d.getAttribute('href'));
    if (wrong.size) found.push(slide.id + ': ' + [...wrong].slice(0, 3).join(', '));
  });
  return found;
}"""


def readable(new):
    """Nobody has to guess on a phone: upright and sideways, large and small, every slide shows its words large enough."""
    decks = sorted((DOCS / 'lectures').glob('*.html'))
    for *size, least in ((390, 664, 9), (360, 560, 8.3), (750, 342, 7.7), (932, 430, 7.7)):
        v = new(*size, has_touch=True, reduced_motion='reduce')
        for deck in decks:
            v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck.name}')
            v.page.wait_for_selector('body.ready')
            v.page.evaluate('document.fonts.ready')
            found = v.page.evaluate(READ, least)
            v.check(f'{deck.name[:10]} at {size[0]}x{size[1]} can be read', not found, found)
        v.page.context.close()


def steps(new):
    """On a phone the slide follows its steps, and a large diagram moves under the finger."""
    where = """() => { // the parts of the last step that a visitor sees
        const b = document.querySelector('.reveal').getBoundingClientRect();
        const parts = [...document.querySelectorAll('.present .current-fragment')].map(p => p.getBoundingClientRect()).filter(r => r.width);
        return parts.some(r => r.top > b.top - 8 && r.top < b.bottom - 20);
    }"""
    for width, height in ((390, 664), (750, 342)):
        v = new(width, height, has_touch=True)
        for slide in ('requirements-s29', 'uml-s48', 'patterns-s08', 'unit-testing-s09'):
            v.open(slide)
            v.lecture()
            n = v.inside("document.querySelectorAll('.marks button').length")
            seen = 0
            for k in range(n):
                v.inside(f"document.querySelectorAll('.marks button')[{k}].click()")
                v.page.wait_for_timeout(700)
                seen += bool(v.inside(f'({where})()'))
            v.check(f'{slide} at {width}: every step comes into sight', seen == n, f'{seen} of {n}')
            top = v.inside("(document.querySelector('.next').click(), document.querySelector('.reveal').scrollTop)")
            v.check(f'{slide} at {width}: the next slide begins at its top', top == 0, top)
        v.page.context.close()
    v = new(390, 664, has_touch=True)
    v.open('uml-s52')
    v.lecture()
    room = v.inside(
        "(() => { const p = document.querySelector('.present .pan'); return p.scrollWidth - p.clientWidth; })()"
    )
    v.check('a large diagram is wider than the phone', room > 100, room)
    if v.engine == 'chromium':
        v.swipe(330, 90, v.title()[1] + 220)
        v.at('a finger on it does not turn the page', '#uml-s52')
        moved = v.inside("document.querySelector('.present .pan')?.scrollLeft")
        v.check('it moves the diagram', (moved or 0) > 60, moved)
    left = "document.querySelector('.present .pan').scrollLeft"
    v.inside(f"{left} = 0; document.querySelector('.present .pan').focus({{ preventScroll: true }})")
    v.page.keyboard.press('ArrowRight')
    v.page.wait_for_timeout(500)
    v.check('the arrow keys move it, too', v.inside(left) > 10, v.inside(left))
    v.at('and the slide stays', '#uml-s52')
    answered(new)


RUNTIME = """window.loadPyodide = () => new Promise(done => setTimeout(done, 700, {
  setStdout(o) { this.say = o.batched; }, setStderr() {}, async loadPackagesFromImports() {}, async runPythonAsync() { this.say('hello'); } }));"""


def answered(new):
    """On a phone the answer of a code window comes into sight, and once, however often somebody presses Run."""
    v = new(390, 664, has_touch=True)
    v.page.route('**/pyodide.js', lambda r: r.fulfill(body=RUNTIME, content_type='text/javascript'))  # a stand-in
    v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/Lecture_09_Testing_interactive.html#s05')
    v.page.wait_for_selector('body.ready')
    out = """() => {
      const card = document.querySelector('.reveal').getBoundingClientRect(), box = document.querySelector('.present .out');
      const r = box.getBoundingClientRect();
      return [box.textContent.trim(), r.top > card.top && r.top + 24 < card.bottom];
    }"""
    v.page.locator('.present .run').tap()
    v.page.evaluate("document.querySelector('.present .run').click()")
    v.page.wait_for_timeout(350)
    first = v.page.evaluate(out)
    v.page.wait_for_timeout(1400)
    last = v.page.evaluate(out)
    good = first[0].startswith('loading the Python') and last[0] == 'hello' and first[1] and last[1]
    v.check('after Run the answer comes into sight, once', good, [first, last])
    v.page.context.close()


DRAWN = (
    """p => p.closest('svg, .term') || p.matches('img') || p.querySelector('svg.fig, img, .term')"""  # as in deck.js
)
SENTENCES = f"""() => {{ // where somebody can click on each sentence that has a part in the drawing, a terminal or a photo
  const drawn = {DRAWN};
  const seen = p => p.matches('.visible') && !p.matches('.fade-out');
  const parts = [...document.querySelectorAll('.present .fragment')];
  return [...document.querySelectorAll('.present .shows')].map((li, n) => {{
    const k = li.dataset.fragmentIndex, mine = parts.filter(p => p.dataset.fragmentIndex === k && drawn(p));
    const stood = parts.some(p => p.matches('.fade-out') && +p.dataset.fragmentIndex > +k && drawn(p)); // a later step takes it away
    return {{ n, k, words: li.textContent.trim().slice(0, 30), drawn: (stood || mine.some(seen)) && parts.some(p => seen(p) && p.dataset.fragmentIndex !== k) }};
  }});
}}"""
WORD = """n => { // a point on the words of a sentence, but not on a link in it
  const li = document.querySelectorAll('.present .shows')[n], card = document.querySelector('.reveal');
  if (card.scrollHeight > card.clientHeight + 1) li.scrollIntoView({ block: 'center' });
  const walk = document.createTreeWalker(li, NodeFilter.SHOW_TEXT), range = document.createRange();
  while (walk.nextNode()) {
    range.selectNodeContents(walk.currentNode);
    for (const r of range.getClientRects()) {
      const x = r.x + r.width / 2, y = r.y + r.height / 2, there = document.elementFromPoint(x, y);
      if (r.width > 3 && li.contains(there) && !there.closest('a, button, textarea')) return [x, y];
    }
  }
}"""
LIT = f"""() => {{ // what is lit in the drawing, and how much of it is in sight
  const drawn = {DRAWN};
  const slide = document.querySelector('.present'), b = document.querySelector('.reveal').getBoundingClientRect();
  const lit = [...slide.querySelectorAll('.lit')].filter(drawn).map(p => p.getBoundingClientRect()).filter(r => r.width || r.height);
  const seen = lit.filter(r => r.bottom > b.top + 6 && r.top < b.bottom - 6 && r.right > b.left && r.left < b.right);
  const light = c => c.match(/[\\d.]+/g).slice(0, 3).map(x => x / 255).map(x => x <= .04 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4)
    .reduce((sum, x, i) => sum + x * [.2126, .7152, .0722][i], 0);
  const ground = e => {{ for (; e; e = e.parentElement) {{ const c = getComputedStyle(e).backgroundColor; if (!/, 0\\)$|transparent/.test(c)) return c; }} return 'rgb(255, 255, 255)'; }};
  const faint = [...slide.querySelectorAll('.lit, .lit *')].filter(e => !e.closest('svg') && [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()))
    .filter(e => {{ const [a, b] = [light(getComputedStyle(e).color), light(ground(e))].sort((x, y) => y - x); return (a + .05) / (b + .05) < 3; }});
  return {{ on: slide.matches('.linked'), lit: lit.length, seen: seen.length, faint: faint.length, at: slide.id, zoom: !!document.querySelector('.zoomed') }};
}}"""


def links(new, part=0, parts=1):
    """A click on a sentence lights its part of the drawing, in sight and until the next click; two arrows lead from step to step."""
    for width, height, finger in ((1280, 800, False), (390, 664, True)):
        v = new(width, height, has_touch=finger, reduced_motion='reduce')
        click = v.page.touchscreen.tap if finger else v.page.mouse.click
        for deck in sorted((DOCS / 'lectures').glob('*.html'))[part::parts]:
            v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck.name}')
            v.page.wait_for_selector('body.ready')
            v.page.evaluate('document.fonts.ready')
            wrong, most = [], (0, '')
            slides = v.page.evaluate("[...document.querySelectorAll('.slides > section')].map(s => s.id)")
            for i, slide in enumerate(slides):
                v.page.evaluate("i => document.querySelectorAll('.list button')[i].click()", i)
                most = max(most, (v.page.locator('.marks button').count(), slide))
                sentences = v.page.evaluate(SENTENCES)
                for one, other in zip(sentences, sentences[1:]):
                    if one['k'] != other['k'] or not other['drawn']:
                        continue
                    for said in (one, other):
                        click(*v.page.evaluate(WORD, said['n']))
                    if not v.page.evaluate(LIT)['on']:
                        wrong.append(f'{slide}: "{other["words"]}" takes the light of "{one["words"]}" away')
                    click(*v.page.evaluate(WORD, other['n']))
                for said in sentences:
                    spot = v.page.evaluate(WORD, said['n'])
                    if not spot:
                        wrong.append(f'{slide}: no word of "{said["words"]}" can be clicked')
                        continue
                    click(*spot)
                    first = v.page.evaluate(LIT)
                    good = first['at'] == slide and not first['zoom'] and first['on'] == said['drawn']
                    if not good or first['faint'] or (said['drawn'] and not first['seen']):
                        wrong.append(f'{slide}: "{said["words"]}" {first}')
                    if said['drawn'] and (again := v.page.evaluate(WORD, said['n'])):
                        click(*again)
                        if v.page.evaluate(LIT)['on']:
                            wrong.append(f'{slide}: "{said["words"]}" stays lit after the second click')
            v.check(f'{deck.name[:10]} at {width}: every sentence lights its part', not wrong, wrong[:6])
            stepped(v, deck.name[:10], width, *most, slides)
        v.page.context.close()


def stepped(v, deck, width, n, slide, slides):
    """The two arrows beside the marks, on the slide of a lecture with the most steps."""
    now = "[...document.querySelectorAll('.marks button')].findIndex(b => b.matches('[aria-current=step]')) + 1"
    can = "['.less', '.onward'].map(b => !document.querySelector(b).disabled)"
    v.page.evaluate("i => document.querySelectorAll('.list button')[i].click()", slides.index(slide))
    way = [v.page.evaluate(now)]
    for button, times in (('.less', n - 1), ('.onward', n - 1)):
        for _ in range(times):
            v.page.click(button)
            way.append(v.page.evaluate(now))
        want = [button != '.less' and n > 1, button == '.less' and n > 1]
        v.check(f'{deck} {slide} at {width}: {button} ends', v.page.evaluate(can) == want, v.page.evaluate(can))
    good = way == [*range(n, 0, -1), *range(2, n + 1)]
    v.check(f'{deck} {slide} at {width}: the arrows lead from step to step', good, way)


def code(new):
    """The code of every slide runs. Its Python comes from the network."""
    v = new(1280, 800, reduced_motion='reduce')
    for deck in sorted((DOCS / 'lectures').glob('*.html')):
        if 'class="pywin' not in deck.read_text():
            continue
        v.page.goto(f'{v.address.rsplit("/", 1)[0]}/lectures/{deck.name}')
        v.page.wait_for_selector('body.ready')
        for slide in v.page.evaluate("[...document.querySelectorAll('section:has(.pywin)')].map(s => s.id)"):
            v.page.evaluate('address => { location.hash = address }', slide)
            v.wait(f"document.querySelector('.present').id === '{slide}'")
            for button in ('.run', '.solution'):
                if not v.page.locator(f'.present {button}').count():
                    continue
                if button == '.solution':
                    v.page.click('.present .solution')
                v.page.click('.present .run')
                said = "document.querySelector('.present .out').textContent"
                v.wait(f"{said} && !{said}.startsWith('loading the Python')", 90000)
                v.page.wait_for_timeout(150)
                found = [
                    x
                    for x in v.page.evaluate(said).splitlines()
                    if x.startswith(('ModuleNotFound', 'SyntaxError', 'The Python'))
                ]
                v.check(f'{deck.name[:10]} {slide} runs', not found, found)


PARTS = {
    'flow': flow,
    'wording': wording,
    'misses': misses,
    'under': under,
    'slips': slips,
    'projects': projects,
    'hover': hover,
    'captions': captions,
    'keys': keys,
    'touch': touch,
    'player': player,
    'bullets': bullets,
    'readable': readable,
    'steps': steps,
    'staff': staff,
    'board': board,
    'alone': alone,
    'scenes': scenes,
    'plain': plain,
    'access': access,
    'code': code,
}
PARTS.update({f'sizes{i + 1}': functools.partial(sizes, part=i, parts=3) for i in range(3)})
PARTS.update({f'beside{i + 1}': functools.partial(beside, part=i, parts=3) for i in range(3)})
PARTS.update({f'links{i + 1}': functools.partial(links, part=i, parts=3) for i in range(3)})
PARTS.update({f'aims{i + 1}': functools.partial(aims, part=i, parts=3) for i in range(3)})
PARTS.update({f'words{i + 1}': functools.partial(words, part=i, parts=4) for i in range(4)})
PARTS.update({f'ways{i + 1}': functools.partial(ways, part=i, parts=3) for i in range(3)})
PARTS.update({f'people{i + 1}': functools.partial(people, part=i, parts=4) for i in range(4)})
PARTS.update({f'windows{i + 1}': functools.partial(windows, part=i, parts=2) for i in range(2)})
PARTS.update({f'slides{i + 1}': functools.partial(slides, part=i, parts=3) for i in range(3)})
PARTS.update({f'phone{i + 1}': functools.partial(slides, part=i, parts=3, size=(390, 844)) for i in range(3)})


def one(engine, part, draft):
    """Runs one part in this process."""
    page = 'draft.html' if draft else 'index.html'
    address = f'http://127.0.0.1:{serve().server_port}/{page}'
    with sync_playwright() as p:
        browser = getattr(p, engine).launch()
        try:
            PARTS[part](lambda *size, **kind: Visitor(browser, address, *size, **kind))
        except Exception as e:  # a visitor who gets stuck is a failure, too
            Visitor.failed.append(f'stuck: {type(e).__name__}: {" ".join(str(e).split())[:300]}')
        browser.close()
    print(f'{engine} {part}: {Visitor.checks} checks, {len(Visitor.failed)} failed')
    print(*(f'  {x}' for x in Visitor.failed), sep='\n', end='\n' if Visitor.failed else '')
    return bool(Visitor.failed)


def main(args):
    draft = '--draft' in args
    names = [a for a in args if not a.startswith('-')]
    engine = names.pop(0) if names and names[0] in ('chromium', 'webkit', 'firefox') else 'chromium'
    if '--here' in args:
        return one(engine, names[0], draft)
    if not (DOCS / 'index.html').exists():
        return 'Build the site first: python3 tools/build.py'

    def run(part):
        command = [sys.executable, __file__, engine, part, '--here'] + ['--draft'] * draft
        done = subprocess.run(command, capture_output=True, text=True)
        print((done.stdout + done.stderr).strip(), flush=True)
        return done.returncode

    with ThreadPoolExecutor(4) as pool:
        return int(any([*pool.map(run, names or PARTS)]))  # all of them, also after one that fails


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
