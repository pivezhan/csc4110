# RUN BOOK: the page of CSC 4110, opened 2026-12-22

Read this section to run the next increment. The fine-grained record is the X-LOG at the end; the run
instructions and the callable blocks are `prompt.md`; the engine the blocks call is `devops/LOOP.md`. Where
this file and `prompt.md` disagree, this file governs. Where either disagrees with `devops/`, this file
governs and the disagreement is written here under RULES THAT BIND.

## How a cycle runs

1. Read THE TASKS below and the CURRENT RUN block at the head of `prompt.md`.
2. Execute the run with the callable blocks `prompt.md` names (P-TAILOR when needed, then P-PLAN, P-CODE,
   P-BUILD, P-TEST, P-RELEASE, P-DEPLOY, P-OPERATE, P-MONITOR), one stage file of `devops/stages/` at a time.
3. Close the run with P-LOG: tick the task items here, append an X-LOG entry here, rewrite the CURRENT RUN
   block in `prompt.md`, mirror it in `devops/STATE.md`.
4. A human gate (G-... below) is never closed by the loop; the item waits and the run continues with what
   does not depend on it.

---

## TARGET

One web page that shows what CSC 4110, Software Engineering, covered in Fall 2026: the semester as a
timeline, and behind every stop its lecture, its reading and its assignment. It is for students, for
colleagues and for anyone who follows a link to it. It is an information page: it shows no grading scale. Lecture 0
shows the house rules of the course as they were taught (gate G-LECTURES), without its weights and letters.

It is a static site. In production means: at https://pivezhan.github.io/csc4110/, the folder `csc4110` of the
owner's site, which is a copy of `docs/` on `main`. The owner gave his word on 2026-12-23; until then it was
private.

| Quality | Number | Measured by |
|---|---|---|
| Size of the first view | under 1 MB | `tools/check.py` |
| Screens it fits, 320 by 568 to 1920 by 1080, upright up to 1024 by 1366 | every word shows, none is cut off; nothing scrolls on the timeline, and from 1024 by 600 up nothing but long code | `tools/browser_test.py sizes1 sizes2 sizes3` |
| Words | none under a picture: at rest in windows from 320 by 280 to 2000 by 1080, when something is chosen on 9 screens, on every way through the page on 3 | `tools/browser_test.py words1 words2 words3 words4 ways1 ways2 ways3 windows1 windows2 captions people` |
| Words on a phone | none smaller than 9 px on a screen of 390 by 664, 8.3 px on 360 by 560, 7.7 px on a phone held sideways; none beside the window, no slide without words | `tools/browser_test.py readable steps` |
| Accessibility | no violation of the WCAG 2.2 A and AA rules that axe-core checks | `tools/browser_test.py access` |
| Movement | half of all frames within 17 ms on a laptop | by hand, see `devops/STATE.md` |
| Browsers | Chromium, WebKit, Firefox | the workflow; until it is on, Chromium and WebKit by hand |

## THE REQUIREMENTS

Origin: the owner, 2026-12-22; R-16 the same evening, R-17 and R-18 on 2026-12-23, R-19 on 2026-12-24,
R-20 to R-23 on 2026-12-25, R-24 and R-25 on 2026-12-26, R-26 on 2026-12-31. All are "must" except R-12, a "should".

| R-id | Requirement (one sentence, testable) | Kind | Acceptance test (what a user does and sees) | Status |
|---|---|---|---|---|
| R-01 | When a visitor opens the page, it shall show the whole semester on one line in the order of its dates. | functional | A-01: open the page; 25 lectures and 4 project meetings stand along one line from September to December | met, 0.3.0 |
| R-02 | When a visitor chooses a stop, the page shall open its lecture. | functional | A-02: click a picture, its lecture opens; type a wrong address, the timeline shows | met, 0.3.0 |
| R-03 | While anything is open, the page shall show a Home icon that leads back to the timeline. | functional | A-03: open a lecture, a reading and an assignment; the gold icon at the top left leads home each time | met, 0.3.0 |
| R-04 | When a visitor chooses a tab, the page shall show that part of the whole semester or, at a stop, of that stop. | functional | A-04: open a lecture, choose Readings; its reading opens. Choose Lectures twice; all lectures show | met, 0.3.0 |
| R-05 | The page shall name the reading of a lecture and its author, say what to look for where the course gave a list, and link to it. | functional | A-05: open a reading; the title, the author, a button and a list of parts are there. A lecture without a reading has no book on its picture | met, 0.3.0 |
| R-06 | The page shall show the exercises of every lecture, each with the way to its slide, and the assignments step by step. | functional | A-06: open Assignments, choose Patterns, choose an exercise; the lecture opens at that slide | met, 0.3.0 |
| R-07 | The lectures shall keep the content that was taught, without quiz hints, and have interactive pictures. | functional | A-07: compare a slide with the one taught; it says the same, the drawing moves | met, 0.3.0 |
| R-08 | The page shall contain no grading scale, nothing about marks outside the house rules of Lecture 0, no student data and no e-mail address. | functional | A-08: search the page for "quiz", "grade" or an address; there is none. Search Lecture 0 for a weight or a letter scale; there is none | met, 1.0.0; the scale left in 1.12.2 |
| R-09 | The page shall show the own name and the repository of a team project only when every member has agreed. | functional | A-09: a name or a repository without the date of the agreement in `src/teams.json` fails the tests; so does a name from `drafts/teams.json` anywhere else | met, 1.1.0; the names follow with T-3 |
| R-10 | Every view shall fit the screens of the table above. | non-functional, usability | A-10: open the timeline, a reading, an assignment and a project on a phone and on a laptop; every word is there | met, 0.3.0 |
| R-11 | The page shall be usable by keyboard and without motion, and keep the rules of the table above. | non-functional, accessibility | A-11: reach a lecture with the arrow keys and Enter, leave it with Escape | met, 0.3.0 |
| R-12 | The page should stay within the numbers for size and movement of the table above. | non-functional, performance | A-12: the first view appears within two seconds on a home connection | met, 0.3.0 |
| R-13 | The page shall work in Chromium, WebKit and Firefox. | non-functional, portability | A-13: the workflow is green for all three | open: T-1.1 |
| R-14 | The site shall load no script of others until a visitor runs the code of a slide. | non-functional, security | A-14: open the page with the network panel; only its own files load | met, 0.3.0 |
| R-15 | The repository shall hold no secret and no draft. | non-functional, security | A-15: list its files; there is no key, no `drafts/` and no `docs/draft*` | met, 0.3.0 |
| R-16 | When a visitor chooses a project, the page shall show its problem, what it does and its final output beside one openly licensed photo that fits them. | functional | A-16: open Projects; one picture stands for each project and no timeline. Click one; its three short texts stand beside the picture | met on the draft page, 0.3.0; public, 1.1.0 |
| R-17 | Everything that others made shall be openly licensed, quoted briefly or left out, and shall name its author. | non-functional, legal | A-17: open `CREDITS.md`; every photo and font has an author and a licence, and a lecture that follows somebody's text says so | met, 1.0.0 |
| R-18 | No picture, sign or book of the page and no person in a drawing shall lie on a word, at rest, when it is chosen or while it moves. | non-functional, usability | A-18: point at every picture of every view, switch between the tabs, turn a phone; every word stays free | met, 1.2.0 |
| R-19 | Every AI model that was used shall be named, with what it did: on the first page, on the first slide of every lecture, and in `README.md` and `CREDITS.md`. | non-functional, legal | A-19: open the page and a lecture; the line leads to the statement, and the names are the same on GitHub | met, 1.6.0 |
| R-20 | When a visitor clicks or taps beside what lies open on a view, on a lecture or on a slide, the page shall close it and show where it was opened. | functional | A-20: open the reading of a lecture and click beside it; the lecture is back at its slide. Do the same with a project, with the list of slides and with an enlarged picture | met, 1.7.0 |
| R-21 | Every sentence, title, label, example and drawing of the page and of this repository shall be its own; what others wrote shall stand only as a quotation with its author, an official text, a name, a command or a term. | non-functional, legal | A-21: put a slide beside the slides it builds on; no line and no example is the same, except a quotation that names its author | met, 1.8.0; the process files, 1.11.1; the public history, 1.12.1 |
| R-22 | When a visitor clicks a sentence or an arrow at a drawing, the drawing shall play the part that belongs to it. | functional | A-22: open Lecture 2, slide 10; the arrow leads to the next requirement, on the board and in its sentence, and Toss stops where the next requirement applies. On any slide click a sentence; its part lights up and builds itself again | met, 1.10.0 and 1.11.0; beside terminals and photos, 1.12.0 |
| R-23 | Every slide shall be readable on a phone, upright and sideways. | non-functional, usability | A-23: open Lecture 2, slide 29, on a phone; every word is there and large enough. Turn the phone; the slide takes the whole width | met, 1.9.2 |
| R-24 | The page and this repository shall ask everyone who uses the material to cite it, and give the citation ready to copy. | functional | A-24: open About; a sentence asks for it and leads to the citation in `README.md`. The button "Cite this repository" on GitHub gives the same one, also for BibTeX | met, 1.13.0 |
| R-25 | The page and this repository shall say under which licence others may reuse what was made for this page, and what that licence leaves out. | non-functional, legal | A-25: open About, `README.md`, Rights, and the repository on GitHub; all three name CC BY 4.0 and, for the code, the MIT licence; the README lists what they leave out | met, 1.14.0; the code, 1.15.0 |
| R-26 | The board game of Lecture 2 shall have an address of its own, where anyone can play it without the course page, in a window of any size and in a frame on a page of others. | functional | A-26: open the address on a phone; the board fits, ten tosses show the ten functional requirements, and the second board its three qualities. Put it into a frame of 480 by 480 that allows no forms; it plays there, too | met, 1.16.0 |

## THE TASKS

One task is one increment unless it says otherwise. A task names the requirement ids it serves.

- [ ] T-1 The timeline with its lectures, readings and assignments, version 0.3.0 (R-01 to R-08, R-10 to R-16)
  - [ ] T-1.1 The workflow is on and green in all three browsers (R-13), behind G-CI
- [ ] T-2 What the owner wants changed after looking at the page, on a computer and on a phone
  - [x] T-2.1 The brief of every team project (R-16)
  - [x] T-2.2 No picture ever lies on a word (R-18)
  - [x] T-2.3 Every bullet once, in every browser (R-07, R-10)
  - [x] T-2.4 The people who taught the course with their own portraits and roles, on the first page and in the
    lectures
  - [x] T-2.5 Pictures of real things in the drawings of the lectures, and drawings to play with (R-07)
  - [x] T-2.6 Lectures 1 to 6 name what they build on, in words of their own (R-17)
  - [x] T-2.7 No object of a drawing lies on a face (R-18)
  - [x] T-2.8 The floor plans of Lecture 6: a house to walk through, and doors for the small one (R-07, R-18)
  - [x] T-2.9 Every AI model is named, with what it did (R-19)
  - [x] T-2.10 A click beside what lies open closes it (R-20)
  - [x] T-2.11 The words of every project show in every window (R-10, R-16)
  - [x] T-2.12 A new portrait of the lecture grader, on the first page and in Lecture 0
  - [x] T-2.13 The later lectures name what they build on, too (R-17)
  - [x] T-2.14 The words of five drawings have room in their boxes (R-18)
  - [x] T-2.15 Every lecture, exercise and drawing in words and examples of this page's own (R-21)
  - [x] T-2.16 The board game of Lecture 2 as a game of its own, played requirement by requirement (R-07, R-22)
  - [x] T-2.17 A new version shows at once, without old copies from a browser's store (R-02)
  - [x] T-2.18 Every slide can be read on a phone, upright and sideways (R-10, R-23)
  - [x] T-2.19 A click on a sentence plays its part of the drawing (R-22)
  - [x] T-2.20 The process files in words of their own (R-21)
  - [x] T-2.21 Fresh readers for every slide, text and address; what they found is repaired and read again (R-07, R-18)
  - [x] T-2.22 The versions before 1.12.1 are out of the public history (R-21)
  - [x] T-2.23 No weights and no letter scale in Lecture 0 (R-08)
  - [x] T-2.24 A citation, and the request to use it, on GitHub and on the About card (R-24)
  - [x] T-2.25 A licence for what was made for this page (R-25)
  - [x] T-2.26 A licence for its code (R-25)
  - [x] T-2.27 The board game on a page of its own, to be shared (R-26)
- [ ] T-3 The names of the teams whose members have all agreed (R-09), and the repositories of those that want it
- [ ] T-4 The first public version, 1.0.0 (all)
  - [x] T-4.1 Everything others made is licensed and credited, nothing personal is left (R-08, R-15, R-17)
  - [x] T-4.2 The repository and the page are public
  - [ ] T-4.3 A walk through the page with a screen reader (R-11)

## THE HUMAN GATES

| Gate | Question | Status |
|---|---|---|
| G-SCOPE | which requirements enter the first increment | answered 2026-12-22: lectures, assignments, readings and projects on one timeline, nothing about marks |
| G-ARCH | the architectural style and the external dependencies: a static site, built by Python's standard library, no framework | open |
| G-SECRET | where credentials live and who rotates them | nothing to decide: the project has none |
| G-CI | who switches the workflow on: the owner adds `.github/workflows/ci.yml` on GitHub. Its text waits in `devops/ci.yml`. Until then branches are merged by hand, and the public page is a copy in the owner's site | open |
| G-RELEASE | the version scheme and who approves release notes | open, proposed: Semantic Versioning, the owner |
| G-PROD | when the repository becomes public and GitHub Pages is switched on | answered 2026-12-23: now, after a check for copyright and personal data |
| G-DATA | which projects appear, and which show their name and their repository | the briefs: answered 2026-12-23, all twelve, each under a plain description; the names and repositories: open until every member of a team has answered |
| G-PHOTO | whether the classroom photo may be public; it shows people from behind | answered with G-PROD; the students are blurred |
| G-LECTURES | whether every lecture may be public as it was taught, the first one with its course rules included | answered with G-PROD |
| G-LICENCE | under which licence others may use the repository | answered 2026-12-26: CC BY 4.0 for the texts, drawings and pictures made for this page, the MIT licence for its code, both with a citation |

## RULES THAT BIND

- The evidence rule and the traceability rule of `devops/LOOP.md` §3 and §4.
- The lectures keep the content as it was taught, in this page's own words, and each names its sources. Their pictures
  move. A new version of a lecture is a new file that ends in `_interactive`; the decks of the course are never edited.
- What others made comes with an open licence and a line in `CREDITS.md`, or stays out. No logo of the
  university.
- No grading scale, and nothing about marks outside the house rules of Lecture 0. No student data, no e-mail address.
  Drafts (`drafts/`, `docs/draft*`) are never committed.
- A Home icon on every view, and no scrolling on the timeline.
- Text on the page is short. New pictures show things, never abstract people.
- `docs/` is built by `tools/build.py` and committed all the same, because the public page is a copy of it. The
  workflow proves that it equals a fresh build.
- The first import went straight to `main`. From run 2 on: a branch per task, a pull request, a green
  workflow, a reader who did not write the change. Until G-CI is answered, the branch is merged by hand.
- New wording of a slide that was taught is compared with the original by somebody who did not write it, before
  it goes out.
- No long dashes in the prose of this repository.
- The assistant commits; anything becomes public only on the owner's word.

## THE RUNBOOK

| When | Do |
|---|---|
| A change goes out | Merge it into `main`. Then, in a clone of `pivezhan/pivezhan.github.io`: `git rm -rq csc4110`, `mkdir csc4110`, and from here `git archive main docs \| tar -x --strip-components 1 -C <that clone>/csc4110`. Commit and push there; the address shows it after about a minute. |
| GitHub Pages is switched on for this repository (Settings, Pages, Deploy from a branch, `main`, `/docs`) | From then on a merge into `main` is enough. Take the folder `csc4110` out of the owner's site. |
| Something is broken | `git revert <commit>` on a branch, merge, then copy as in the first row. The last healthy version is back; the diagnosis comes after. |
| A team has agreed | `README.md`, Name a project. |
| A team wants to leave the page | Take it out of `src/teams.json` and its three pictures out of `docs/projects/`, build, merge. Leaving the history too is a decision of the owner. |
| Is it healthy? | The address answers, the timeline draws itself within two seconds, the last workflow run on `main` is green (once it is on, G-CI). |
| The computer is lost | `git clone`; the repository holds everything that builds the site. |

## WHAT THE RECORD SUPPORTS AND WHAT IT DOES NOT

Verified, with evidence in `devops/STATE.md`: the counts, links and rules (unit tests); every way through the
page, the keyboard, touch, every view on 17 screens, words that stay free of pictures at every moment, and
the accessibility rules (browser tests). The projects are tested with and without their names; the draft page
shows all names.

Not verified: the page on a real phone or tablet, with a screen reader, or by a visitor who has not seen it
before.

## X-LOG

| X-id | Date | Run | Increment | What closed | What stayed open and why | Next increment |
|---|---|---|---|---|---|---|
| X001 | 2026-12-22 | 0, the setup run | P-TAILOR | `devops/PROFILE.md`, the notes at the foot of every stage | G-ARCH, G-RELEASE, G-PROD, G-DATA, G-PHOTO, G-LECTURES, G-LICENCE: the owner's | T-1 |
| X002 | 2026-12-23 | 1 | T-1 | version 0.3.0 stands in the owner's private preview; R-01 to R-08, R-10 to R-12 and R-14 to R-16 are met, evidence in `devops/STATE.md`; the profile was read again and stamped | T-1.1: the workflow, and with it Firefox and the weekly audit, waits for G-CI; the tag waits for G-RELEASE; nobody has walked through the preview yet | none outside a gate: the loop idles (L-10) |
| X003 | 2026-12-23 | 2 | T-4.1, T-4.2 | the repository is public, and version 1.0.1 is at https://pivezhan.github.io/csc4110/; R-08, R-15 and R-17 are met; a second reader compared every slide with new wording with the slide as taught, evidence in `devops/STATE.md` | T-1.1 waits for G-CI, and with it pull requests; the tags wait for G-RELEASE; T-2: the owner's walk through the page; T-4.3: a screen reader | none outside a gate: the loop idles (L-10) |
| X004 | 2026-12-23 | 3 | T-2.1 | version 1.1.0: the briefs of all twelve team projects, each under a plain description, with a licensed photo; R-09 and R-16 are met in public | T-3: names and repositories wait for the answers of the teams (G-DATA); T-1.1 waits for G-CI; the tags wait for G-RELEASE | T-2.2 |
| X005 | 2026-12-23 | 4 | T-2.2 | version 1.2.0: R-18 is met, evidence in `devops/STATE.md`; a fault of the public versions before it, an empty first page on some phones held sideways, is found and gone | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X006 | 2026-12-24 | 5 | T-2.3 to T-2.7 | versions 1.2.1, 1.3.0 and 1.4.0: every bullet once in every browser; pictures of real things in the lectures and drawings to play with; the portraits of the people who taught the course, one role corrected; Lectures 1 to 6 name what they build on, in words of their own; no object lies on a face; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X007 | 2026-12-24 | 6 | T-2.8, T-2.9 | version 1.5.0: the floor plan of Lecture 6 is the model of a house that somebody walks through, room by room, with the size of each; it has the five bedrooms that the client on the same slide asks for; the small house on the title slide has doors, too. Version 1.6.0: R-19 is met, every AI model is named with what it did; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X008 | 2026-12-25 | 7 | T-2.10 to T-2.12 | version 1.7.0: R-20 is met, a click or a tap beside what lies open closes it and leads back to where it was opened; About and the AI-use statement lie on a lecture instead of closing it; every project shows its words in every window, which since 1.2.0 it had not in very tall ones; a new portrait of the lecture grader; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X009 | 2026-12-25 | 8 | T-2.13, T-2.14 | version 1.7.1: the later lectures name what they build on, too, Lecture 17 the course and the research of Amiangshu Bosu, Lecture 21 the book of Václav Rajlich, Lecture 24 the slides of Highline College; short examples in seven more lectures name where they come from; `CREDITS.md` lists them all. Version 1.7.2: the words of five drawings have room in their boxes; two faults of the browser test are gone; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X010 | 2026-12-26 | 9 | T-2.15 to T-2.22 | versions 1.8.0 to 1.12.1: every lecture, exercise and drawing and every process file is in words and examples of this page's own (R-21); the board game of Lecture 2 is a game that visitors play, one requirement after the other; a click on a sentence plays its part of the drawing (R-22); every slide can be read on a phone, upright and sideways (R-23); a new version shows at once; sixteen fresh readers went through everything, and what they found is repaired; the versions before 1.12.1 are out of the public history; the profile was read again; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X011 | 2026-12-26 | 10 | T-2.23 | version 1.12.2: at the word of the owner, Lecture 0 no longer shows the weights of the course and the letter scale; its first two slides name the dates in their place; R-08 says so; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X012 | 2026-12-26 | 11 | T-2.24 | version 1.13.0: R-24 is met, the page and the repository ask for a citation and give it ready to copy; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X013 | 2026-12-26 | 12 | T-2.25 | version 1.14.0: the owner answered G-LICENCE for the texts, drawings and pictures made for this page, CC BY 4.0; R-25 is met; evidence in `devops/STATE.md` | the licence of the code waits for G-LICENCE, T-3 for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X014 | 2026-12-26 | 13 | T-2.26 | version 1.15.0: the owner answered the rest of G-LICENCE, anyone may use the code with a citation: the MIT licence, with the author, the title and the address in its copyright line; evidence in `devops/STATE.md` | T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
| X015 | 2026-12-31 | 14 | T-2.27 | version 1.16.0: the board game of Lecture 2 on a page of its own, which the owner wants to share; it plays in a window of any size and in a frame, and the build takes its boards out of the lecture; R-26 is met; evidence in `devops/STATE.md` | whether X plays it inside a post shows only when the owner posts the link; T-3 waits for G-DATA, T-1.1 for G-CI, the tags for G-RELEASE; T-4.3: a screen reader; nobody has tried a real phone | none outside a gate: the loop idles (L-10) |
