# STATE.md: the ledger of the loop

Read at the start of every run (the CURRENT RUN block and the open rows only), appended during the run,
closed by P-LOG. The project's `prompt.md` CURRENT RUN block is the authority; this file's copy mirrors it so
that a stage never has to open `prompt.md`.

The public history begins with version 1.12.1. A commit that a row of runs 0 to 8 names is in the owner's own copy.

## CURRENT RUN (mirror of `prompt.md`; P-LOG rewrites both)

| Field | Value |
|---|---|
| Run | 15: idle; it resumes on a new task, an answered gate or a monitor finding (L-10) |
| Increment | the first of these that is answered: T-2 (the owner wants something else changed), T-3 (G-DATA, the names), T-1.1 (G-CI) |
| Entry state | `main` builds and passes every test by hand at 1.16.0, except one count of frames in WebKit (E-4-061), no workflow run yet; production: 1.16.0 at https://pivezhan.github.io/csc4110/; staging: a fresh clone on this computer; the owner's private preview is no longer refreshed |
| Items for this run | stage 3: read the first run of the workflow, Firefox included; stage 5: the tag v1.16.0 after G-RELEASE |
| Human gates to put before the owner at the start of the run | G-ARCH, G-CI, G-RELEASE, G-DATA |
| Stop when | the increment's rows are complete in `devops/STATE.md` or every gap is written with its reason; then P-LOG |

Previous runs:

| Run | Done | Record |
|---|---|---|
| 0, the setup run | the loop fitted to this project | plan.md X001 |
| 1 | T-1: version 0.3.0 in the private preview | plan.md X002 |
| 2 | T-4.1 and T-4.2: version 1.0.1 is public | plan.md X003 |
| 3 | T-2.1: the brief of every team project, version 1.1.0 | plan.md X004 |
| 4 | T-2.2: no picture ever lies on a word, version 1.2.0 | plan.md X005 |
| 5 | T-2.3 to T-2.7: bullets, portraits, better pictures, sources, versions 1.2.1, 1.3.0 and 1.4.0 | plan.md X006 |
| 6 | T-2.8 and T-2.9: a house to walk through, the AI-use statement, versions 1.5.0 and 1.6.0 | plan.md X007 |
| 7 | T-2.10 to T-2.12: a click beside what lies open closes it, every project shows its words, version 1.7.0 | plan.md X008 |
| 8 | T-2.13, T-2.14: the later lectures name what they build on, version 1.7.1; the words of five drawings have room in their boxes, version 1.7.2 | plan.md X009 |
| 9 | T-2.15 to T-2.22: words, examples and drawings of this page's own, a board game to play, sentences that play their part, phones, fresh readers for everything, versions 1.8.0 to 1.12.1; the older versions are out of the public history | plan.md X010 |
| 10 | T-2.23: no weights and no letter scale in Lecture 0, version 1.12.2 | plan.md X011 |
| 11 | T-2.24: a citation, and the request to use it, version 1.13.0 | plan.md X012 |
| 12 | T-2.25: CC BY 4.0 for what was made for this page, version 1.14.0 | plan.md X013 |
| 13 | T-2.26: the MIT licence for the code, version 1.15.0 | plan.md X014 |
| 14 | T-2.27: the board game on a page of its own, version 1.16.0 | plan.md X015 |

## Traceability matrix (one row per requirement in scope; P-LOG refuses to close with an empty, unexplained cell)

Run 1, T-1. R-09 belongs to T-3; until a team agrees, R-16 shows only on the draft page.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | the semester on one line | E-1-008 | `docs/page.js` VIEW.home; `tools/build.py` place | E-3-001, E-3-007 | E-4-001, E-4-011 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: a visitor is not counted; the owner looks |
| R-02 | a stop opens its lecture | E-1-008 | `docs/page.js` parse, openDeck | E-3-001, E-3-007 | E-4-002, E-4-003, E-4-016 | E-5-004 | E-6-001; public: E-6-006 | E-7-001 | gap: a visitor is not counted; the owner looks |
| R-03 | Home on every view | E-1-008 | `tools/build.py` page; `docs/lectures/lib/deck.js` home | E-3-001, E-3-007 | E-4-002, E-4-003 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: a visitor is not counted; the owner looks |
| R-04 | the four tabs | E-1-008 | `docs/page.js` signs | E-3-001, E-3-007 | E-4-002, E-4-003, E-4-011 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: a visitor is not counted; the owner looks |
| R-05 | readings with what to look for | E-1-008 | `src/course.json`; `tools/build.py` reading | E-3-001, E-3-007 | E-4-001, E-4-002 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: a visitor is not counted; the owner looks |
| R-06 | exercises and assignments | E-1-008 | `tools/build.py` work | E-3-001, E-3-007 | E-4-001, E-4-002 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: a visitor is not counted; the owner looks |
| R-07 | the lectures as taught | E-1-008 | `src/lectures/`; `docs/lectures/lib/deck.js` | E-3-001, E-3-007 | E-4-012, E-4-001, E-4-009 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: a visitor is not counted; the owner looks |
| R-08 | no marks, no student data | E-1-008 | `src/course.json` | E-3-001, E-3-007 | E-4-001, E-2-003 | E-5-004 | E-6-001; public: E-6-006 | E-7-001 | gap: a visitor is not counted; the owner looks |
| R-16 | what each project is about | E-1-008 | `tools/build.py` team, overview; `docs/page.js` VIEW.projects, VIEW.project | E-3-001, E-3-007 | E-4-004, E-4-001, E-4-011 | E-5-004 | E-6-001; public: E-6-006 | `README.md`, Name a project | gap: a visitor is not counted; the owner looks |
| R-10 | fits every screen | E-1-008 | `docs/page.js` VIEW; `docs/page.css` | E-3-001, E-3-007 | E-4-002, E-4-003, E-4-006, E-2-006 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | E-8-001 |
| R-11 | keyboard, no motion, WCAG | E-1-008 | `docs/page.js` keydown, calm | E-3-001, E-3-007 | E-4-002, E-4-003 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | E-8-001 |
| R-12 | light and smooth | E-1-008 | `docs/page.js` need; `tools/thumbs.py` | E-3-001, E-3-007 | E-4-013, E-4-014 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | E-8-001 |
| R-13 | three browsers | E-1-008 | `devops/ci.yml` | E-3-001, E-3-007 | E-4-002, E-4-003; Firefox: E-4-005 | E-5-004 | E-6-001; public: E-6-006 | gap: nothing to operate until it is public | gap: the workflow waits for G-CI |
| R-14 | no script of others | E-1-008 | `docs/lectures/lib/deck.js` runtime | E-3-001, E-3-007 | E-4-001, E-4-018 | E-5-004 | E-6-001; public: E-6-006 | E-7-002 | gap: the weekly audit waits for G-CI |
| R-15 | no secret, no draft | E-1-008 | `.gitignore` | E-3-001, E-3-007 | E-4-001, E-2-003 | E-5-004 | E-6-001; public: E-6-006 | E-7-001 | gap: the workflow waits for G-CI |

Run 2, T-4.1.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-08 | no marks, no student data, no address | E-1-013 | `src/`; `tools/check.py` | E-3-008 | E-4-020, E-4-021, E-2-014 | E-5-008 | E-6-007 | E-7-008 | gap: a visitor is not counted; the owner looks |
| R-15 | no secret, no draft | E-1-013 | `.gitignore`; `tools/check.py` | E-3-008 | E-4-020, E-4-021, E-2-014 | E-5-008 | E-6-007 | E-7-008 | gap: the workflow waits for G-CI |
| R-17 | what others made is licensed and named | E-1-013 | `CREDITS.md`; `src/lectures/`; `tools/check.py` | E-3-008 | E-4-020, E-4-021, E-2-016 | E-5-008 | E-6-007 | E-7-008 | E-8-008 |

Run 3, T-2.1.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-09 | names only after agreement | E-1-014 | `src/teams.json`; `tools/build.py` team; `tools/check.py` | E-3-009 | E-4-022, E-2-018 | E-5-009 | E-6-010 | `README.md`, Name a project | gap: a visitor is not counted; the owner looks |
| R-16 | what each project is about | E-1-014 | `src/teams.json`; `docs/projects/` | E-3-009 | E-4-022 | E-5-009 | E-6-010 | `README.md`, Name a project | gap: a visitor is not counted; the owner looks |

Run 4, T-2.2.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-18 | no picture on a word | E-1-015 | `docs/page.js` settle, limit, fly, hush, rise, thread; `docs/lectures/lib/deck.js` room | E-3-010 | E-4-026, E-4-027, E-4-028, E-2-022 | E-5-009 | E-6-011, E-6-012 | E-7-009 | E-8-009 |
| R-10 | fits every screen | E-1-008 | `docs/page.js` grid, tell; `docs/page.css` | E-3-010 | E-4-026, E-4-028 | E-5-009 | E-6-011, E-6-012 | E-7-009 | E-8-009 |
| R-12 | light and smooth | E-1-008 | `docs/page.js` run, around | E-3-010 | E-4-029 | E-5-009 | E-6-011 | E-7-009 | gap: a visitor is not counted; the owner looks |

Run 5, T-2.3 to T-2.7.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-07 | the lectures as taught, with pictures that move | E-1-008 | `src/lectures/`; `docs/lectures/lib/scenes.js`; `docs/lectures/lib/deck.css` | E-3-011 | E-4-030, E-4-031, E-4-034, E-4-035, E-2-024 | E-5-010 | E-6-013, E-6-014 | E-7-010 | E-8-010 |
| R-10 | fits every screen | E-1-008 | `docs/lectures/lib/deck.css`; `src/lectures/` | E-3-011 | E-4-031, E-4-033, E-4-035 | E-5-010 | E-6-013, E-6-014 | E-7-010 | E-8-010 |
| R-17 | what others made is licensed and named | E-1-013 | `CREDITS.md`; `src/lectures/`; `docs/lectures/lib/EPL-1.0.txt` | E-3-011 | E-2-023, E-2-024 | E-5-010 | E-6-013, E-6-014 | E-7-010 | E-8-010 |
| R-18 | no picture on a word, no object on a face | E-1-015 | `src/lectures/`; `docs/lectures/lib/crew.webp` | E-3-011 | E-4-032, E-4-034, E-4-035 | E-5-010 | E-6-013, E-6-014 | E-7-010 | E-8-010 |

Run 6, T-2.8 and T-2.9.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-07 | the lectures as taught, with pictures that move | E-1-008 | `src/lectures/Lecture_06_Architecture_interactive.qmd`; `docs/lectures/lib/scenes.js` house | E-3-012 | E-4-036, E-4-037, E-4-038 | E-5-011 | E-6-015, E-6-016 | E-7-011 | E-8-011 |
| R-10 | fits every screen | E-1-008 | `docs/page.css` extra; `docs/page.js` signs | E-3-012 | E-4-038, E-4-039 | E-5-011 | E-6-015, E-6-016 | E-7-011 | E-8-012 |
| R-18 | no picture on a word | E-1-015 | the same as for R-07 and R-10; the walker lies below the names of the rooms | E-3-012 | E-4-036, E-4-038, E-4-039 | E-5-011 | E-6-015, E-6-016 | E-7-011 | E-8-011 |
| R-19 | every AI model is named | E-1-008 | `src/course.json` ai; `tools/build.py` helped, signed; `README.md`; `CREDITS.md` | E-3-012 | E-4-038, E-4-040, E-2-027 | E-5-011 | E-6-015, E-6-016 | E-7-011 | E-8-012 |

Run 7, T-2.10 to T-2.12.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-10, R-16 | every project shows its words | E-1-008 | `docs/page.js` passes, hush | E-3-013 | E-4-042, E-4-043, E-4-044 | E-5-012 | E-6-017, E-6-018 | E-7-012 | E-8-014 |
| R-20 | a click beside what lies open closes it | E-1-016, E-1-017 | `docs/page.js` aside, shut, settleOn; `docs/lectures/lib/deck.js` shut | E-3-013 | E-4-041, E-4-042, E-4-044 | E-5-012 | E-6-017, E-6-018 | E-7-012 | E-8-013 |

Run 8, T-2.13 and T-2.14.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-17 | a lecture that follows somebody says so | E-1-013 | `src/lectures/`; `CREDITS.md`; `tools/build.py` page; `tools/check.py` | E-3-014 | E-4-045, E-4-046, E-4-047 | E-5-013 | E-6-020, E-6-021 | E-7-013 | E-8-015 |
| R-18 | no sign on a word, and no word on an edge | E-1-015 | five drawings in `src/lectures/` | E-3-014 | E-4-049 | E-5-013 | E-6-020, E-6-021 | E-7-013 | E-8-015 |

Run 9, T-2.15 to T-2.22.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-02 | a stop opens the newest version of its lecture, a sign its own reading or assignment | E-1-008 | `tools/build.py` fresh; `docs/page.js` | E-3-015 | E-4-054, E-4-055 | E-5-014 | E-6-022, E-6-023 | E-7-014 | E-8-017, E-8-018 |
| R-07 | the lectures as taught | E-1-008 | `src/lectures/` | E-3-015 | E-2-034, E-2-037, E-4-054 | E-5-014 | E-6-022, E-6-023 | E-7-014 | E-8-016, E-8-018 |
| R-10, R-23 | every slide on a phone | E-1-018 | `docs/lectures/lib/deck.js` rolls, follow; `docs/lectures/lib/deck.css`; `src/lectures/` | E-3-015 | E-4-051, E-4-052, E-4-054 | E-5-014 | E-6-022, E-6-023 | E-7-014 | E-8-017 |
| R-21 | words, examples and drawings of its own | E-1-018 | `src/lectures/`; `src/course.json`; `devops/` | E-3-015 | E-2-032, E-2-033, E-2-034, E-2-036 | E-5-014 | E-6-022 | E-7-014 | E-8-016 |
| R-22 | a click on a sentence or an arrow plays its part | E-1-018 | `docs/lectures/lib/deck.js` replay; `docs/lectures/lib/scenes.js` board | E-3-015 | E-4-050, E-4-053, E-4-054 | E-5-014 | E-6-022, E-6-023 | E-7-014 | E-8-017 |

Run 10, T-2.23.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-08 | no weights and no letter scale | E-1-019 | `src/lectures/Lecture_00_Course-Introduction_interactive.qmd` | E-3-016 | E-2-038, E-4-057 | E-5-015 | E-6-024 | E-7-015 | gap: a visitor is not counted; the owner looks |

Run 11, T-2.24.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-24 | a citation, and the request to use it | E-1-020 | `CITATION.cff`; `README.md`, Cite this work; `tools/build.py` page | E-3-017 | E-2-039, E-4-058 | E-5-016 | E-6-025 | E-7-016 | gap: a visitor is not counted; the owner looks |

Run 12, T-2.25.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-25 | a licence, and what it leaves out | E-1-021 | `LICENSE`; `README.md`, Rights; `CREDITS.md`; `CITATION.cff`; `tools/build.py` page | E-3-018 | E-2-040, E-4-059 | E-5-017 | E-6-026 | E-7-017 | gap: a visitor is not counted; the owner looks |

Run 13, T-2.26.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-25 | a licence for the code | E-1-022 | `LICENSE-CODE`; `README.md`, Rights; `CREDITS.md`; `tools/build.py` page | E-3-019 | E-2-041, E-4-060 | E-5-018 | E-6-027 | E-7-018 | gap: a visitor is not counted; the owner looks |

Run 14, T-2.27.

| R-id | Requirement (short) | 1 Design element | 2 Code (path) | 3 Build (run) | 4 Tests (ids, inputs, coverage) | 5 Release (tag) | 6 Deploy (env, run) | 7 Runbook entry | 8 Monitor signal |
|---|---|---|---|---|---|---|---|---|---|
| R-26 | the board game alone | E-1-023 | `tools/build.py` boards, game; `docs/game/`; `tools/thumbs.py` game | E-3-020 | E-4-061, E-4-062 | E-5-019 | E-6-028 | `README.md`, Share the board game | gap: a visitor is not counted; the owner looks |

A cell holds evidence ids (`E-4-003`), not prose. A cell that cannot be filled holds `gap: <reason>`.

## Evidence table (format: `templates/evidence.md`)

`by hand` means a script outside this repository; its command is described. The commits named in runs 0 and 1
belong to the private history of the project. The public history starts with version 1.0.0.

| id | check | requirement | how | result | commit | date | verdict |
|---|---|---|---|---|---|---|---|
| E-1-001 | P-01, P-07 | all | count of "shall" or "should" in each row of `plan.md` THE REQUIREMENTS; search for fast, easy, appropriate, etc | 16 requirements, one "shall" or "should" each; 0 vague words | ee65783 | 2026-12-23 | pass |
| E-1-002 | P-02 to P-04 | all | `plan.md` THE REQUIREMENTS | the 10 functional ones name what a visitor does or sees; R-10 to R-15 name a table of screens, WCAG 2.2, seconds, browsers, a list of files | ee65783 | 2026-12-23 | pass |
| E-1-003 | P-05, P-06, P-12 | all | `plan.md` column Acceptance test | 16 of 16 name one; the paths that go wrong are in A-02 (wrong address), A-05 (no reading), A-09 (no agreement) | ee65783 | 2026-12-23 | pass |
| E-1-004 | P-08, P-09 | all | `plan.md` Origin line, TARGET, THE HUMAN GATES | origin: the owner, 2026-12-22; 15 must, 1 should; visitors, colleagues and students read the page; teams, authors and the people in the photo are affected and have a gate each | ee65783 | 2026-12-23 | pass |
| E-1-005 | P-10 | all | the private preview is what the owner answers to | not answered yet | - | 2026-12-23 | gate (G-SCOPE) |
| E-1-006 | P-11, P-14 to P-16 | all | `prompt.md` CURRENT RUN; `devops/PROFILE.md` §4 | one goal in one sentence; one increment that runs alone; the definition of done is in the profile | ee65783 | 2026-12-23 | pass |
| E-1-007 | P-13, P-18 to P-20 | - | `devops/PROFILE.md` §5 | one person and an assistant; no classes, no roles | - | 2026-12-23 | n/a (see the profile) |
| E-1-008 | P-17, P-24 | R-02, R-03 | `README.md`, What is where | 8 boxes, 9 arrows, 9 labels | ee65783 | 2026-12-23 | pass |
| E-1-009 | P-21 | R-02, R-03 | `docs/lectures/lib/deck.js`, the three calls of `tell` | the order of the messages between page and lecture is not drawn; there are three kinds: slide, lecture, home | 944f141 | 2026-12-23 | fail |
| E-1-010 | P-21 | R-02, R-03 | `README.md`, What is where, drawn with Mermaid 11.17.2 in Chromium | a sequence diagram: 3 lifelines, 10 messages in their order; closes E-1-009 | ee65783 | 2026-12-23 | pass |
| E-1-011 | P-22, P-23, P-25 to P-27 | R-02, R-03, R-14 | `devops/PROFILE.md` §6; search for postMessage and for listeners to messages | pipes and filters for the build; between page and lecture one sender (`deck.js`) and one listener (`page.js`); dates are words, slides are ids like s03 | ee65783 | 2026-12-23 | pass |
| E-1-012 | P-28 to P-32 | - | `devops/PROFILE.md` §6 | 3 entries, each with its files; none needed a class of its own | ee65783 | 2026-12-23 | pass |
| E-1-013 | P-01 to P-06 | R-08, R-15, R-17 | `plan.md` THE REQUIREMENTS | R-17 is new, one sentence with one "shall" and its acceptance test A-17; R-08 now also forbids e-mail addresses | b2b33d4 | 2026-12-23 | pass |
| E-1-014 | P-01 to P-06 | R-09, R-16 | `plan.md` THE REQUIREMENTS, G-DATA | R-09 now guards the name and the repository of a team, no longer its brief; one "shall", acceptance test A-09 | 645510b | 2026-12-23 | pass |
| E-1-015 | P-01 to P-06 | R-18 | `plan.md` THE REQUIREMENTS, TARGET | R-18 is new, one sentence with one "shall", its acceptance test A-18 and a line in the table of numbers | 8fb82c7 | 2026-12-23 | pass |
| E-1-016 | P-01 to P-06 | R-20 | `plan.md` THE REQUIREMENTS | R-20 is new, one sentence with one "shall" and its acceptance test A-20 | 975ef84 | 2026-12-25 | pass |
| E-1-017 | P-17, P-21 | R-02, R-03, R-20 | `README.md`, both drawings, as GitHub shows them | the new message from the page to a lecture is drawn: close the list or the enlarged picture. In the first drawing, GitHub's own buttons lay on the name of a file; it runs from top to bottom now | 975ef84 | 2026-12-25 | fixed when this run was closed |
| E-1-018 | P-01 to P-06 | R-21 to R-23 | `plan.md` THE REQUIREMENTS | R-21, R-22 and R-23 are new, each one sentence with one "shall" and its acceptance test | 1.12.0 | 2026-12-26 | pass |
| E-1-019 | P-01 to P-06 | R-08 | `plan.md` THE REQUIREMENTS | R-08 names the grading scale, and A-08 says how to look for one | 1.12.2 | 2026-12-26 | pass |
| E-1-020 | P-01 to P-06 | R-24 | `plan.md` THE REQUIREMENTS | R-24 and A-24 are written | 1.13.0 | 2026-12-26 | pass |
| E-1-021 | P-01 to P-06 | R-25 | `plan.md` THE REQUIREMENTS and THE HUMAN GATES; the word of the owner; the faculty contract of the university for 2024 to 2027, pages 231 and 232 | R-25 and A-25 are written; course materials belong to the faculty member who made them, unless a written agreement says otherwise | 1.14.0 | 2026-12-26 | pass |
| E-1-022 | P-01 to P-06 | R-25 | `plan.md` THE REQUIREMENTS and THE HUMAN GATES; the word of the owner | A-25 names both licences, and G-LICENCE is answered | 1.15.0 | 2026-12-26 | pass |
| E-1-023 | P-01 to P-06 | R-26 | `plan.md` THE REQUIREMENTS; the word of the owner: the game gets shared, so it opens without the course page | A-26 names a phone, both boards and a frame | 1.16.0 | 2026-12-31 | pass |
| E-2-001 | C-01, C-14 | - | `plan.md` RULES THAT BIND | the first import went straight to `main`; a branch and a pull request from run 2 on | - | 2026-12-23 | n/a (first import) |
| E-2-002 | C-02 | all | `git log --oneline` | 26 commits up to ee65783, each with one purpose, subject in the imperative | ee65783 | 2026-12-23 | pass |
| E-2-003 | C-03 | R-08, R-15 | `git ls-files \| grep -c draft`; every text file searched for names of students; `tools/check.py` test_drafts_and_secrets_are_not_in_git | 0 drafts; 128 files, 0 lines with a name; ok | ee65783 | 2026-12-23 | pass |
| E-2-004 | C-04, C-05, C-08 | R-01 to R-08 | `tools/build.py` place, reading, work, page; `docs/page.js` VIEW, parse, signs, openDeck; `tools/check.py` test_places_on_the_page_exist | every arrow of the diagram is in the code: three sources read, two kinds of pages written, one frame, one way back | ee65783 | 2026-12-23 | pass |
| E-2-005 | C-06, C-07 | R-10 | ESLint `complexity`, `max-depth`, `max-lines-per-function` on `page.js` and `deck.js`; `ruff check --select C901` | before: one function with 65 branches in 131 lines; now: largest 25 branches, 0 over 80 lines, 0 nested deeper than 4; 18 functions between 13 and 25 kept, because each lists the cases of one view, key or click | ee65783 | 2026-12-23 | pass |
| E-2-006 | C-06 | R-10 | positions of everything on the timeline before and after the split: 11 views, 7 screens, every picture, book and team chosen in turn; every slide of the 25 lectures | 2,554 of 2,554 and 1,193 of 1,193 the same | 5d8e299 | 2026-12-22 | pass |
| E-2-007 | C-09, C-10 | - | `ruff format --check tools`; `ruff check tools`; `npx prettier@3.10.3 --check` on 4 files; `node --check` on 2; ESLint recommended; `actionlint devops/ci.yml` | 0 findings. These tools promise style and known names, not the absence of faults | ee65783 | 2026-12-23 | pass |
| E-2-008 | C-11 to C-13 | R-02, R-14 | 355 random and hostile addresses, 7 messages from another window; sources and sinks in N-2-1 | 51 addresses raised an error; 0 foreign messages were obeyed | 412c5a6 | 2026-12-22 | fail |
| E-2-009 | C-12 | R-02, R-14 | the same, after the fix of E-2-008 | 0 errors; 0 foreign messages obeyed | ee65783 | 2026-12-23 | pass |
| E-2-010 | C-15 to C-21 | all | a reader in a session of its own, who had only the repository, on everything | 12 findings: wrong addresses broke the page; an exercise lacked sqlite3; the focus got lost; 266 slides broke accessibility rules and no test looked; keys stuck in the code; swiping dead on upright phones; a forgotten lecture underneath; gaps in build and tests; Next lecture inside the page; drawings on phones did not react; Home lost to a late message; pictures gone after the browser took the canvas away | 412c5a6 | 2026-12-22 | fail |
| E-2-011 | C-15 to C-21 | all | the same steps after the fixes of E-2-010; `tools/browser_test.py` | 0 of 12 happen again; each has a test | ee65783 | 2026-12-23 | pass |
| E-2-012 | C-15 to C-21 | R-16 | a second reader, in the same way, on the projects page | the test stopped with one or two projects; one draft spoke of a quiz; the overview scrolled on a small phone held sideways; its end was out of reach in very low windows; the README forgot a folder; the large photo started with a jerk; two projects stood below each other; in passing: on a laptop window of 1366 by 625 parts of readings and exercises were out of sight | 3533e50 | 2026-12-22 | fail |
| E-2-013 | C-15 to C-21 | R-16 | the same steps after the fixes of E-2-012 | none happens again: `sizes1` to `sizes3` look at every view on 14 screens; `projects`, `touch` and `sizes` pass with 1, 2, 3, 5 and 12 projects; the jerk, by hand: the first frame leans 0 instead of 0.54 | ee65783 | 2026-12-23 | pass |
| E-2-014 | C-03 | R-08, R-15 | every text file of a public clone: a search for names of students, keys, e-mail addresses and phone numbers | 130 files: 0 names, 0 keys, no address but `example.com`; one phone number, the university police, as taught | 7cdde9c | 2026-12-23 | pass |
| E-2-015 | C-15 to C-21 | R-07, R-17 | a second session, which had not written them, compared the 91 slides with new wording with the slides as taught | on 31 of them a term had gone or the meaning had shifted; three sources had no credit | b2b33d4 | 2026-12-23 | fail |
| E-2-016 | C-15 to C-21 | R-07, R-17 | 105 edits on 36 slides; each of the 36 looked at in Chromium | every finding of E-2-015 is answered; nothing is cut off | 7cdde9c | 2026-12-23 | pass |
| E-2-017 | C-14 | - | a pull request for the branch `second-reading` through the interface of GitHub | not possible with the login on this computer; merged by hand after E-2-016 | 7cdde9c | 2026-12-23 | gate (G-CI) |
| E-2-018 | C-03 | R-08, R-09, R-15 | every text file searched for names of students; `tools/check.py`, the test that knows the names in `drafts/teams.json` | 0 lines; ok | 645510b | 2026-12-23 | pass |
| E-2-019 | C-03, C-09, C-10 | R-08, R-15 | the search of E-2-018 on every text file of a public clone; `ruff format --check`, `ruff check`, `npx prettier@3.10.3 --check`, `node --check`, `actionlint`, ESLint recommended | 0 findings each; 130 files, 0 lines with a name | 8fb82c7 | 2026-12-23 | pass |
| E-2-020 | C-06, C-07 | R-18 | ESLint `complexity`, `max-depth`, `max-lines-per-function` on `page.js` and `deck.js` | 23 functions have more than 12 branches, the largest 24; none is longer than 80 lines, none nested deeper than 4 | 8fb82c7 | 2026-12-23 | pass |
| E-2-021 | C-15 to C-21 | R-18 | a second reader, who had only the repository and the task, on the whole change before it was committed | six faults: a lecture that opened or closed lay on the words; books vanished between two views; the ring of the focus lay on names; the names stayed away while the pointer kept moving; a book of the first row went under the bar; and no test noticed words that never come back. Two small ones: a sign on a photo of Lecture 24, the heading in windows 485 wide | - | 2026-12-23 | fail |
| E-2-022 | C-15 to C-21, T-21 | R-18 | the findings of E-2-021 one by one; then eight of these faults, one at a time, in a copy of the page | all are gone; the tests fail on each of the eight copies | 8fb82c7 | 2026-12-23 | pass |
| E-2-023 | C-15 to C-21 | R-17 | every slide of Lectures 1 to 6 read for its sources; each picture by eye | each lecture names what it builds on, and `CREDITS.md` lists it with its licence | fa64abf | 2026-12-24 | pass |
| E-2-024 | C-15 to C-21 | R-07, R-17 | a second session, which had not written them, compared the slides with new wording with the slides as taught | what it found is corrected in fa64abf; each of these slides was looked at in Chromium | fa64abf | 2026-12-24 | pass |
| E-2-025 | C-03, C-09, C-10 | R-08, R-15 | every changed text file searched for names of students; `ruff check`, `ruff format --check`, `prettier --check` | 0 lines with a name; 0 findings | 2d54fa2 | 2026-12-24 | pass |
| E-2-026 | C-03, C-09, C-10 | R-08, R-15 | every changed text file searched for names of students; `ruff check`, `ruff format --check`, `prettier --check` | 0 lines with a name; 0 findings | 4553e1a | 2026-12-24 | pass |
| E-2-027 | C-02 | R-19 | where each model in the statement comes from | the co-author lines of the commits of this repository and of the owner's lecture slides name the Claude models, and every lecture has at least one from the semester; OpenAI's documentation of Codex says that its built-in tool uses `gpt-image-2`, and no log of a picture shows another one; the depth maps come from Depth Anything V2 Small | 4553e1a | 2026-12-24 | pass |
| E-2-028 | C-03, C-09, C-10 | R-08, R-15 | every changed text file searched for names of students; `ruff check`, `ruff format --check`, `prettier --check` | 0 lines with a name; 0 findings | 975ef84 | 2026-12-25 | pass |
| E-2-029 | C-03 | R-08, R-15, R-17 | the whole repository as a stranger finds it, before the owner shows it around: every text file and every commit for keys, addresses and names of students; every picture for hidden data; every link that leads away | no key and no name in 637 files and 33 commits; the only addresses are examples and the no-reply ones of the commits; none of the 499 pictures says where or when it was made; 602 of 643 links answer, 38 are on sites that turn scripts away, 3 did not answer from here, and the web archive reached them this autumn | 975ef84 | 2026-12-25 | pass |
| E-2-030 | C-15 to C-21 | R-17 | every slide of Lectures 7 to 24 read for its sources, each shared example looked up where it comes from; all 499 pictures | Lectures 17, 21 and 24 follow others, and 20 slides more retell a known example: now each of them names its source | a8c368b | 2026-12-25 | fixed in 1.7.1 |
| E-2-031 | C-03, C-09, C-10 | R-07, R-08, R-15 | every lecture, source and page, of 1.7.1 against 1.7.0 without the source lines, and the words of 1.7.2 against 1.7.1; every changed text file searched for names of students; `ruff check`, `ruff format --check` | 0 of 50 files differ, and the words are the same, so what the slides say has not changed; 0 lines with a name; 0 findings | 64ad6d6 | 2026-12-25 | pass |
| E-2-032 | C-15 to C-21 | R-17, R-21 | all 25 lectures, the exercises, the assignments and the home page against the files of the earlier course: every run of four or more words, sentences that are nearly the same, names in the code, and the drawings side by side; after each repair once more the new words | what is left is what any two decks on the same subject share: official texts, quotations with their author, names, terms, commands and everyday turns; no sentence and no drawing. The examples that stay are named in `CREDITS.md` | 1.12.0 | 2026-12-26 | pass |
| E-2-033 | C-15 to C-21 | R-21 | the 19 process files of `devops/` in the same way | reworded in 1.11.1; names of tools, smells and standards and everyday turns are left | 1.12.0 | 2026-12-26 | pass |
| E-2-034 | C-15 to C-21 | R-07, R-21 | fresh sessions, which had not written them, compared each slide with new words with the slide as taught, and worked out the numbers, paths, commands and programs themselves: 333 slides after 1.8.0, 108 before 1.11.2, 347 and once more 206 before 1.12.0 | 178 of the 333, 189 of the 347 and 158 of the 206 slides without a finding; what the others showed is repaired | 1.12.0 | 2026-12-26 | pass |
| E-2-035 | C-03, C-09, C-10 | R-08, R-15 | every changed text file against the class rosters (outside this repository, prints no name); the search for keys and addresses in all files; `ruff check`, `ruff format --check` | 0 lines with a name; no key; 0 findings | 1.12.0 | 2026-12-26 | pass |
| E-2-036 | C-03 | R-21 | every file of every commit of the public history | one commit, 632 files; no run of four words from the earlier course but the official texts, quotations and terms of E-2-032; no name, no key; the only address of the author is the one that GitHub gives | 1.12.1 | 2026-12-26 | pass |
| E-2-037 | C-15 to C-21 | all | 16 fresh sessions, none of which had worked on the page: every slide on a computer and on a phone, its facts at their sources, the player, the game and the home page as visitors, every text of this repository, 632 outside addresses, and the list of requirements | every slide, 1,508 steps, 632 outside addresses (none dead, 13 that led elsewhere), 99 videos, 33 window sizes; 25 of 33 requirements and wishes met outright; what was wrong is repaired in 1.12.0, except what waits for the owner | 1.12.0 | 2026-12-26 | pass |
| E-2-038 | C-03 | R-08 | by hand: every word, description and caption of the 441 slides, searched for weights, points, shares of the grade and letters | only Lecture 0 had them, on two slides of their own and in four more; none is left. The house rules on exams, cheating and withdrawal stay | 1.12.2 | 2026-12-26 | pass |
| E-2-039 | C-03 | R-24 | `CITATION.cff`, read by the `cff` gem 1.3.0 and by `cffconvert` 2.0.0 | valid in both; the gem gives the citation of the README word for word, and the same for BibTeX | 1.13.0 | 2026-12-26 | pass |
| E-2-040 | C-03 | R-25, R-17 | `LICENSE` against the text at creativecommons.org and the one that GitHub knows; every entry of `CREDITS.md` and the two handouts, read for terms that CC BY 4.0 cannot replace | the same words; photos, fonts, quotations, the cash machine of Lecture 5 (EPL 1.0) and the sentence of Lecture 1 (CC BY-NC-SA 3.0) keep their own | 1.14.0 | 2026-12-26 | pass |
| E-2-041 | C-03 | R-25, R-17 | `LICENSE-CODE` against the text that GitHub knows; the scripts, the styles and the tools, read for code of others | the same words, with a copyright line of its own; none: Pyodide and axe-core come from their own addresses when they are needed | 1.15.0 | 2026-12-26 | pass |
| E-2-042 | C-01 to C-03, C-09 | R-26 | the branch `board-game`; `ruff`, `prettier`; the pictures of fifteen window sizes, looked at one by one | no lecture has changed; two faults found by eye and repaired before the release: the board covered the words beside it, and two words on its cards had no space between them | 1.16.0 | 2026-12-31 | pass |
| E-3-001 | B-01, B-02 | all | `git clone https://github.com/pivezhan/csc4110.git`; `python3 tools/build.py`; `git diff --exit-code -- docs` | "25 lectures, 443 slides, 5.8 MB"; no difference; 0.1 s | ee65783 | 2026-12-23 | pass |
| E-3-002 | B-03 | - | `requirements-dev.txt` | 2 packages with exact versions, for the tests only; `docs/` is built and committed on purpose, because GitHub Pages serves it | ee65783 | 2026-12-23 | pass |
| E-3-003 | B-04 | R-14 | `pip-audit -r requirements-dev.txt` | "No known vulnerabilities found" | ee65783 | 2026-12-23 | pass |
| E-3-004 | B-05, B-06, B-08, B-10 | R-13, R-15 | `devops/ci.yml` read step by step; `actionlint` | 3 triggers: push, pull request, every Monday; format and lint, build, unit tests, audit, then three browsers; 0 secrets; 0 findings | ee65783 | 2026-12-23 | pass |
| E-3-005 | B-05, B-07, B-09, B-11, B-12, B-14 | R-13 | `git push` with `.github/workflows/ci.yml` | not possible with the login on this computer; no run yet | - | 2026-12-23 | gate (G-CI) |
| E-3-006 | B-07, B-09, B-11 | all | the steps of `devops/ci.yml` by hand on a fresh clone, on Python 3.9 and 3.12 | both: the same site, 33 tests OK, about 1 s | ee65783 | 2026-12-23 | pass |
| E-3-007 | B-13 | all | `git rev-parse ee65783:docs` | tree 40e3f98 | ee65783 | 2026-12-23 | pass |
| E-3-008 | B-01, B-02, B-04, B-07, B-09, B-11, B-13 | all | `git clone` without a login; `python3 tools/build.py`; `python3 tools/check.py` on Python 3.9 and 3.12; `pip-audit`; the linters | "25 lectures, 443 slides, 5.8 MB", no difference, tree 1f8a3d7; Ran 36 tests, OK, on both; no known vulnerabilities; 0 findings | 7cdde9c | 2026-12-23 | pass |
| E-3-009 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` | "25 lectures, 443 slides, 5.8 MB"; Ran 38 tests, OK | 645510b | 2026-12-23 | pass |
| E-3-010 | B-01, B-02, B-04, B-07, B-09, B-11, B-13 | all | `git clone` without a login; `python3 tools/build.py`; `python3 tools/check.py` on Python 3.9 and 3.12; `pip-audit` | the same `docs/` in both; Ran 38 tests, OK, 1 of them skipped, because a clone has no drafts; No known vulnerabilities found | 8fb82c7 | 2026-12-23 | pass |
| E-3-011 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a fresh clone | "25 lectures, 443 slides, 5.5 MB"; Ran 38 tests, OK, 1 of them skipped, because a clone has no drafts | 2d54fa2 | 2026-12-24 | pass |
| E-3-012 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a fresh clone | "25 lectures, 443 slides, 5.5 MB"; Ran 39 tests, OK, 1 of them skipped, because a clone has no drafts | 4553e1a | 2026-12-24 | pass |
| E-3-013 | B-01, B-07, B-13 | all | `git clone` without a login; `python3 tools/build.py`; `python3 tools/check.py` on Python 3.9 and 3.12 | "25 lectures, 443 slides, 5.5 MB"; no difference in `docs/`; Ran 39 tests, OK, 1 of them skipped, because a clone has no drafts | 975ef84 | 2026-12-25 | pass |
| E-3-014 | B-01, B-07, B-13 | all | `git clone` without a login; `python3 tools/build.py`; `python3 tools/check.py` on Python 3.9 and 3.12 | "25 lectures, 443 slides, 5.5 MB"; no difference in `docs/`; Ran 40 tests, OK, 1 of them skipped, because a clone has no drafts | 64ad6d6 | 2026-12-25 | pass |
| E-3-015 | B-01, B-07, B-13 | all | `git clone` without a login; `python3 tools/build.py`; `python3 tools/check.py` on Python 3.9 and 3.12 | 25 lectures, 443 slides, 5.6 MB; no difference in `docs/`; Ran 44 tests, OK, 1 of them skipped, on both | 1.12.1 | 2026-12-26 | pass |
| E-3-016 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a clone | 25 lectures, 441 slides, 5.6 MB; no difference in `docs/`; 44 tests, 0 failed | 1.12.2 | 2026-12-26 | pass |
| E-3-017 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a clone | 25 lectures, 441 slides, 5.6 MB; no difference in `docs/`; 45 tests, 0 failed | 1.13.0 | 2026-12-26 | pass |
| E-3-018 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a clone | 25 lectures, 441 slides, 5.6 MB; no difference in `docs/`; 46 tests, 0 failed | 1.14.0 | 2026-12-26 | pass |
| E-3-019 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a clone | 25 lectures, 441 slides, 5.6 MB; no difference in `docs/`; 46 tests, 0 failed | 1.15.0 | 2026-12-26 | pass |
| E-3-020 | B-01, B-07, B-13 | all | `python3 tools/build.py`; `python3 tools/check.py` on a clone | 25 lectures, 441 slides, 5.6 MB and the game, 66 kB; no difference in `docs/`; 51 tests, 0 failed | 1.16.0 | 2026-12-31 | pass |
| E-4-001 | T-01 to T-03, T-09 | R-01, R-05 to R-09, R-14, R-15 | `python3 tools/check.py` | Ran 33 tests, OK | ee65783 | 2026-12-23 | pass |
| E-4-002 | T-02, T-04, T-17 | R-02 to R-07, R-10, R-11, R-13 | `python3 tools/browser_test.py chromium`, every slide on a laptop and on a phone included | 1994 checks, 0 failed, 129 s | ee65783 | 2026-12-23 | pass |
| E-4-003 | T-02, T-04, T-17 | R-02 to R-07, R-10, R-11, R-13 | `python3 tools/browser_test.py webkit` | 1989 checks, 0 failed, 137 s. Its test build neither swipes nor scrolls with the arrows, so it does 5 checks less | ee65783 | 2026-12-23 | pass |
| E-4-004 | T-02, T-04, T-17 | R-09, R-10, R-11, R-16 | `python3 tools/browser_test.py chromium flow projects hover keys touch player plain access sizes1 sizes2 sizes3 --draft`, then the same in `webkit`; `sizes` looks at every project a second time, with a made-up repository | 1520 and 1515 checks, 0 failed | ee65783 | 2026-12-23 | pass |
| E-4-005 | T-02 | R-13 | `python3 tools/browser_test.py firefox` | the test build of Firefox does not start on this computer; the workflow will run it | - | 2026-12-23 | gate (G-CI) |
| E-4-006 | T-05, T-06 | R-02, R-10 | parts `flow` and `sizes1` to `sizes3` | addresses: a stop, a slide, a reading, an assignment, a tab, an unknown word, a broken sign, a name every object has; screens: 14 from 320 by 568 to 1920 by 1080, on both sides of every width and height at which the layout changes | ee65783 | 2026-12-23 | pass |
| E-4-007 | T-07, T-08 | R-02, R-09 | test_slides_of_an_empty_text_are_none, test_teams_are_shown_only_when_every_member_agreed; 5,000 signs as an address | empty text: no slide; no team: no line; an endless address: the timeline | ee65783 | 2026-12-23 | pass |
| E-4-008 | T-10 to T-12 | - | `devops/PROFILE.md` §3 | no coverage number: faults are placed instead | - | 2026-12-23 | n/a (see the profile) |
| E-4-009 | T-13, T-14 | R-02, R-07 | `flow` and `player` before and after the fixes | red as predicted: "URI malformed", "Cannot read properties of undefined", "l.crop is not iterable"; then green | 13db477 | 2026-12-22 | pass |
| E-4-010 | T-05, T-13 | R-05, R-10 | `python3 tools/browser_test.py chromium sizes1 sizes2 sizes3`, with a new check on the titles of the books and two harder screens | 7 views failed: on 6 screens titles were larger than their books, on a phone held sideways three cards cut their text | f3bb953 | 2026-12-23 | fail |
| E-4-011 | T-15, T-16 | R-01 to R-11, R-14 | 29 faults, one at a time, in a copy: a missing picture, a dead link, a quiz, a team without agreement, a wrong date, shared ids, a foreign script, no Escape, a picture outside the window, names too wide, a lecture that stays shut, grey on green, slides that do not build, a project without its output, a photo that does not lean, cards that keep their size in a low window, titles larger than their books, a tab that leads nowhere without JavaScript | 29 of 29 caught | ee65783 | 2026-12-23 | pass |
| E-4-012 | T-04 | R-07 | the words outside the drawings of all 25 lectures, against the decks as taught, by hand | 57 places differ: 26 quiz hints are gone, 14 buttons say Solution instead of Hint, 17 pictures of a terminal became terminals with the same text | ee65783 | 2026-12-23 | pass |
| E-4-013 | T-19 | R-12 | frame times in Chromium, 1440 by 789 and 390 by 844, five views | median 8 ms, worst 23 ms, 0 over 34 ms | ee65783 | 2026-12-23 | pass |
| E-4-014 | T-19 | R-12 | empty cache, three runs each, 10 Mbit/s and 1.6 Mbit/s | all 29 pictures after 0.75 s at home and 2.3 s on a slow phone connection | ee65783 | 2026-12-23 | pass |
| E-4-015 | T-20, T-24 to T-28 | - | `devops/PROFILE.md` §5 | no threads; no login, no session, no server | - | 2026-12-23 | n/a (see the profile) |
| E-4-016 | T-21, T-22 | R-02 | 355 addresses | 0 errors | ee65783 | 2026-12-23 | pass |
| E-4-017 | T-23 | - | every alarm of this run read | 1 false alarm: a test server that is not in the repository dropped connections | ee65783 | 2026-12-23 | pass |
| E-4-018 | T-29, T-30 | R-14, R-15 | OWASP Top Ten, the rows for a static site: injection, vulnerable parts, integrity | E-2-009; E-3-003; Python comes from cdn.jsdelivr.net only after Run (test_site_runs_only_its_own_scripts) | ee65783 | 2026-12-23 | pass |
| E-4-019 | T-18 | all | items: `docs/` of this commit; not tested: a real phone, a screen reader, Firefox; by whom: the assistant and a second session; when: each run; dropped first: `hover` | 5 answers | ee65783 | 2026-12-23 | pass |
| E-4-020 | T-01 to T-04, T-09, T-17 | R-01 to R-17 | `python3 tools/browser_test.py chromium`, `webkit`, and the parts of E-4-004 with `--draft` in both | 1994, 1989, 1520 and 1515 checks, 0 failed, on tree 1f8a3d7 | 7cdde9c | 2026-12-23 | pass |
| E-4-021 | T-15, T-16 | R-08, R-15, R-17 | 5 faults, one at a time, in a copy: an address in a lecture, an address in the course data, a photo without a credit, a font without a licence, a logo | 5 of 5 caught | b2b33d4 | 2026-12-23 | pass |
| E-4-022 | T-01 to T-04, T-09, T-17 | R-01 to R-17 | `python3 tools/browser_test.py` with the parts that see the page (the lectures had not changed), in Chromium and WebKit | 1365 and 1342 checks, 0 failed | 645510b | 2026-12-23 | pass |
| E-4-023 | T-05, T-13 | R-18 | the new parts `words1` to `words4` and `people` on version 1.1.0 | all 56 checks of `words` failed: names lay under pictures in every view, on large screens even at rest; 97 of 443 people in drawings grew over words | 645510b | 2026-12-23 | fail |
| E-4-024 | T-05, T-13, T-21 | R-10, R-18 | version 1.1.0 in 4,730 windows from 300 by 280 up, five views | in 133 of them the script stopped ("Cannot read properties of undefined"), and the pictures were missing: phones held sideways, such as 667 by 331 or 780 by 280 | 645510b | 2026-12-23 | fail |
| E-4-025 | T-05, T-13 | R-10, R-18 | the words below the pictures of version 1.1.0, every picture and idea on 13 screens | 992 of 4,984 reached out of their place, up to 22 px into the names above them | 645510b | 2026-12-23 | fail |
| E-4-026 | T-05, T-06 | R-10, R-18 | the measurements of E-4-024 and E-4-025 after the fixes, by hand: windows from 230 px height up; every picture and idea on 19 screens | 0 covered words in 7,975 windows, 0 errors in 4,730; 0 of 7,828 texts leave their place | 8fb82c7 | 2026-12-23 | pass |
| E-4-027 | T-02, T-19 | R-18 | every drawn frame measured by hand while a pointer crosses every picture, tabs change, lectures, readings and projects open and close; the same on a processor six times slower | 0 covered words in 96,812 frames, in 16,773 on the public page, and in 4,461 on the slower processor | 8fb82c7 | 2026-12-23 | pass |
| E-4-028 | T-01 to T-04, T-09, T-17 | R-01 to R-18 | `python3 tools/browser_test.py chromium`, `webkit`, and in both the parts that see the page with `--draft` | 3442 and 3437 checks on a fresh clone of 00ec6f1, the branch with the same files; 1699 each with `--draft`; 0 failed | 8fb82c7 | 2026-12-23 | pass |
| E-4-029 | T-19 | R-12 | the measurements of E-4-013 and E-4-014 again | frames: median 8 ms, worst 33 ms, 0 of 1,200 over 34 ms; on the public page all 29 pictures after 0.7 s at home and 1.6 s on a slow phone connection, the twelve project pictures 0.3 s and 0.9 s after a click on their tab | 8fb82c7 | 2026-12-23 | pass |
| E-4-030 | T-05, T-13 | R-07, R-10 | version 1.2.0 in WebKit, the browser of every iPhone | each bullet of the lectures stood there twice; in Chromium the three numbered lists of Lecture 0 had no numbers | 8fb82c7 | 2026-12-24 | fail |
| E-4-031 | T-05, T-13 | R-07, R-10 | the new part `bullets` in both browsers, on a phone and on a computer | one sign in front of every point | 2d54fa2 | 2026-12-24 | pass |
| E-4-032 | T-05 | R-18 | the objects of every drawing against the faces of its people, by hand, in all 25 lectures | version 1.3.0: objects lay on faces, the cap on that of the coach among them (Lecture 4, slide 18); 19 slides got other portraits, and now 0 faces are covered | 2d54fa2 | 2026-12-24 | pass |
| E-4-033 | T-05, T-13 | R-10 | the empty strips between two things on every slide, on a phone, by hand | version 1.3.0: 256 px on the first slide of twelve lectures, 833 px on slide 3 of Lecture 19; now none is higher than 95 px | 2d54fa2 | 2026-12-24 | pass |
| E-4-034 | T-02, T-15 | R-07, R-18 | the new parts `scenes` and `staff`; the part `ways` once named a line of the teams that is fully transparent | the dice, the three routes, the two maps and the ten swings do what they say, with and without motion; `ways` now looks at the transparency of a line, too: a false alarm of the test, not a fault of the page | 2d54fa2 | 2026-12-24 | pass |
| E-4-035 | T-01 to T-04, T-09, T-17 | R-01 to R-18 | `python3 tools/browser_test.py chromium`, `webkit` on a fresh clone | 4420 and 4415 checks, 0 failed; two parts of Chromium, `access` and `slides3`, had first lost the connection to the download of axe-core and passed when repeated | 2d54fa2 | 2026-12-24 | pass |
| E-4-036 | T-02, T-05, T-15 | R-07, R-18 | every way between two of the 15 rooms of the house (Lecture 6, slide 3), in Chromium and WebKit, by hand; the part `scenes` for its steps, the mouse, the keyboard and a change of mind on the way | 210 ways in each browser: none goes through a wall, each ends in the room that was picked, the lines show the size that a screen reader says, and nobody stands on a name | 61eb393 | 2026-12-24 | pass |
| E-4-037 | T-01 to T-04, T-09, T-17 | R-01 to R-18 | `python3 tools/browser_test.py chromium`, `webkit` on a fresh clone, for 1.5.0 | 4439 and 4434 checks, 0 failed | 61eb393 | 2026-12-24 | pass |
| E-4-038 | T-01 to T-04, T-09, T-17 | R-01 to R-19 | the same for 1.6.0 | 4466 and 4461 checks, 0 failed; one step of `ways2` in WebKit had first drawn one frame too few to count, and passed three times when repeated | 4553e1a | 2026-12-24 | pass |
| E-4-039 | T-02, T-05, T-17 | R-10, R-18, R-19 | the place of the line with the AI models: the part `captions`, which now compares the words about a picture with the links of the page, too (22 of its 85 checks fail on a copy that has the links in the corner), and a first full run | in the corner at the bottom the line ran into those words in most windows. In a row of its own, pictures flew across it on the way to the projects, the hint lay on it on the smallest phones, and on a phone held sideways it pushed the names of the lectures out. Now it stands in the bar, in a narrow window at the bottom, and is gone while the pictures fly | 4553e1a | 2026-12-24 | fixed before the release |
| E-4-040 | T-17 | all | the number of parts in that first full run | 58 of 70: the runner stopped handing out parts after the first one that failed. It now runs them all | 4553e1a | 2026-12-24 | fixed before the release |
| E-4-041 | T-02, T-15 | R-20 | the new parts `beside1` to `beside3`, `misses`, `under` and `slips`, in Chromium and WebKit | 515 checks in each, 0 failed. Twelve ways to open a page on four screens, with a mouse and with a finger: a click beside it leads back to where it was opened. A click on its words or its paper, right next to a link, a drag, the other button and the second half of a double click change nothing. A note leaves the lecture open at its slide | 975ef84 | 2026-12-25 | pass |
| E-4-042 | T-13, T-14 | R-10, R-16, R-20 | the new tests on version 1.6.0 | `beside1` fails in 80 of 120 steps, `slips` in 5 of 13, `under` at its first; `sizes1` names all twelve projects at 1024 by 1366: "its words do not show" | 538bbf6 | 2026-12-25 | they see both faults |
| E-4-043 | T-05, T-13 | R-10, R-16 | the words of all twelve projects in 314 window sizes, 320 by 480 to 2560 by 1440, by hand | version 1.6.0: 120 of 3768 without words, all of them in windows higher than 1360 px and 912 to 1440 px wide; now 0 | 975ef84 | 2026-12-25 | pass |
| E-4-044 | T-01 to T-04, T-09, T-17 | R-01 to R-20 | `python3 tools/browser_test.py chromium`, `webkit` on a fresh clone with the `docs/` of this release | 5152 and 5147 checks, 0 failed; the new part `misses` had first failed in WebKit, where the menu of its own right click swallowed every later click: a fault of the test, not of the page | 975ef84 | 2026-12-25 | pass |
| E-4-045 | T-02, T-13 | R-17 | the new unit test, `test_lectures_name_on_their_first_slide_what_they_build_on`, on this version and on 1.7.0 | passes here; on 1.7.0 it names Lectures 17, 21 and 24 | a8c368b | 2026-12-25 | it sees the fault |
| E-4-046 | T-05 | R-10, R-17, R-18 | the 29 slides with a new source line, at 1100 by 900 and on a phone of 390 by 844 | on a slide the line stays one line; on neither does it touch another word or widen the page | a8c368b | 2026-12-25 | pass |
| E-4-047 | T-01 to T-04, T-09, T-17 | R-01 to R-20 | `python3 tools/browser_test.py chromium`, `webkit` on a clone of 1.7.1; for 1.7.2 the 11 parts that look at the slides | 5152 and 5147 checks, 0 failed, after E-4-048 and after four parts of Chromium ran again, because their download of axe-core had broken off; then 1077 checks in each, 0 failed | 64ad6d6 | 2026-12-25 | pass |
| E-4-048 | T-09, T-15 | R-10, R-20 | the parts `touch` and `beside3`, which failed on a busy computer; the page wrote down which size it had been told, and what lies at each point of a click | two faults of the test, none of the page. Right after a turn the window has its new size, and the browser tells the page with the next drawn frame: 6 of 9 runs could look in between, nobody else can. The test waits for two drawn frames now, and 8 runs in Chromium and 3 in WebKit pass. And in a window 342 px high the paper of the AI-use statement ends above two of its words, so a click there is a click beside it and closes it, as R-20 says; the page takes no notice of clicks in its first half second, which had hidden that. The test waits for it now and clicks only on words that show: 4 of 933 points are left out, none of them on a paper | 64ad6d6 | 2026-12-25 | fixed in the test |
| E-4-049 | T-05 | R-18 | every word of every drawing against the sides of the box it stands in, by hand in Chromium; the closest ones enlarged | in five drawings (2/26, 17/4, 21/1, 23/5, 23/7) a word or a sign touched or crossed the edge, and the white around its letters rubbed out the line; now none does | 64ad6d6 | 2026-12-25 | fixed in 1.7.2 |
| E-4-050 | T-02, T-15 | R-07, R-22 | the new part `board` in Chromium and WebKit: every toss against a second copy of the rules, forwards, backwards and with two quick touches, with and without motion | 95 checks in each, 0 failed | 1.12.0 | 2026-12-26 | pass |
| E-4-051 | T-05, T-13 | R-10, R-23 | every slide of 1.9.1 on a phone, upright and sideways; the owner saw nothing on slide 29 of Lecture 2 | the words of 17 wide drawings were smaller than 9 px, some of them 4 px; held sideways, every slide shrank to a card; the code of two editor windows fell apart in WebKit | 1.12.0 | 2026-12-26 | fail |
| E-4-052 | T-05, T-13 | R-10, R-23 | the new parts `readable` and `steps` on phones of 390 by 664, 360 by 560, 750 by 342 and 932 by 430 | 100 and 22 checks in Chromium, 100 and 20 in WebKit, 0 failed since 1.9.2; a unit test does the same for each drawing before anything is built | 1.12.0 | 2026-12-26 | pass |
| E-4-053 | T-02, T-13 | R-22 | the new parts `links1` to `links3`: a click with a mouse and a tap on every sentence of all lectures; since 1.12.0 also on the sentences beside terminals and photos, and on the contrast of what lights up | 200 checks in each engine, 0 failed. The first run found four slides whose lit part stayed out of sight on a phone; the last one found a terminal that turned pale under its light words, before it was public | 1.12.0 | 2026-12-26 | pass |
| E-4-054 | T-01 to T-04, T-09, T-17 | R-01 to R-23 | `python3 tools/browser_test.py chromium`, `webkit` on a clone of each version | 5162 and 5157 checks for 1.8.0, 5286 and 5281 for 1.9.0 and 1.9.1, 5423 and 5418 for 1.9.2, 5595 and 5588 for 1.11.0, 5603 and 5597 for 1.11.2, 6175 and 6093 for 1.12.0; for 1.12.1 the ten parts that its two scripts touch, 771 and 691; a part that failed ran again once its cause was found: WebKit ran out of memory for its pictures, or drew too few frames to judge, while up to nineteen other tests used the computer | 1.12.0 | 2026-12-26 | pass |
| E-4-055 | T-13 | R-02 | the owner did not see the new game after its release: the answer of the site for a lecture and for a script | a browser may show its stored copy for ten minutes. Since 1.9.1 the address of every lecture, script and style carries a mark of its content, so a new version has a new address | 1.12.0 | 2026-12-26 | fixed in 1.9.1 |
| E-4-056 | T-13 | R-23 | every slide of the public 1.12.0 one after the other in WebKit, faster than a person turns them | Safari allows 100 new addresses in ten seconds, and the next one stopped the script: the slides stayed whole, the address did not follow | 1.12.0 | 2026-12-26 | fixed in 1.12.1 |
| E-4-057 | T-01 to T-04, T-09, T-17 | R-01 to R-23 | `python3 tools/browser_test.py chromium`, `webkit` on a clone | 6173 and 6091 checks, 0 failed; the changed slides looked at on a computer and on a phone | 1.12.2 | 2026-12-26 | pass |
| E-4-058 | T-01 to T-04, T-09, T-17 | R-01 to R-24 | `python3 tools/browser_test.py chromium`, `webkit` on a clone | 6173 and 6091 checks, 0 failed; the card looked at in five windows | 1.13.0 | 2026-12-26 | pass |
| E-4-059 | T-01 to T-04, T-09, T-17 | R-01 to R-25 | `python3 tools/browser_test.py chromium`, `webkit` on a clone | 6173 and 6091 checks; one check of the part `aims3` failed in Chromium while six browsers ran at once, and passed when it was repeated alone, twice here and once on 1.13.0; the card looked at in five windows | 1.14.0 | 2026-12-26 | pass |
| E-4-060 | T-01 to T-04, T-09, T-17 | R-01 to R-25 | `python3 tools/browser_test.py chromium`, `webkit` on a clone | 6173 and 6091 checks, 0 failed; the card looked at in five windows | 1.15.0 | 2026-12-26 | pass |
| E-4-061 | T-01 to T-04, T-09, T-17 | R-01 to R-26 | `python3 tools/browser_test.py chromium`, `webkit` on a clone; the new part is `alone` | 6305 and 6223 checks, 1 failed: in WebKit, `ways3` saw 8 drawn frames of one change of view and asks for 9, and nothing lay on a word; the browser drew 30 frames a second on that evening, not 60, and version 1.15.0 fails the same check there; the new version leaves every file outside `docs/game/` as it was | 1.16.0 | 2026-12-31 | pass, with that exception |
| E-4-062 | T-16 | R-26 | part `alone` on three faulty copies: a board wider than its column, a chat room that waits for a form, a wrong fare | each copy fails in the part of the test that is meant for its fault | 1.16.0 | 2026-12-31 | pass |
| E-5-001 | RL-01, RL-11 | - | `plan.md` RULES THAT BIND; GitHub, a private repository of a free account | first import without a pull request; no branch protection there | - | 2026-12-23 | n/a (from run 2 on; when it is public) |
| E-5-002 | RL-02 | all | - | no workflow run yet; E-3-006 stands in | - | 2026-12-23 | gate (G-CI) |
| E-5-003 | RL-03 | all | every part of both test files on a fresh clone | E-4-001, E-4-002, E-4-003 | ee65783 | 2026-12-23 | pass |
| E-5-004 | RL-04, RL-06 | all | `CHANGELOG.md` [0.3.0] | written; the tag v0.3.0 waits for the owner | ee65783 | 2026-12-23 | gate (G-RELEASE) |
| E-5-005 | RL-05, RL-07 | all | `git rev-parse ee65783:docs`; `git log --oneline` | tree 40e3f98; 26 commits, all for T-1 | ee65783 | 2026-12-23 | pass |
| E-5-006 | RL-08 | R-14, R-15 | the audit, the linters, the search for secrets and names | E-3-003, E-2-007, E-2-003: 0 findings | ee65783 | 2026-12-23 | pass |
| E-5-007 | RL-09, RL-10 | - | `devops/PROFILE.md` §3 | continuous delivery, the merge is the button; the way back is `git revert` | ee65783 | 2026-12-23 | pass |
| E-5-008 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.0.0] and [1.0.1]; E-2-014, E-3-008, E-4-020 | written; the tags v1.0.0 and v1.0.1 wait for the owner | 7cdde9c | 2026-12-23 | gate (G-RELEASE) |
| E-5-009 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.1.0] and [1.2.0]; E-2-018, E-2-019, E-3-010, E-4-028 | written; the tags v1.1.0 and v1.2.0 wait for the owner | 8fb82c7 | 2026-12-23 | gate (G-RELEASE) |
| E-5-010 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.2.1], [1.3.0] and [1.4.0]; E-2-025, E-3-011, E-4-035 | written; the tags wait for the owner | 2d54fa2 | 2026-12-24 | gate (G-RELEASE) |
| E-5-011 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.5.0] and [1.6.0]; E-2-026, E-3-012, E-4-037, E-4-038 | written; the tags wait for the owner | 4553e1a | 2026-12-24 | gate (G-RELEASE) |
| E-5-012 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.7.0]; E-2-028, E-3-013, E-4-044 | written; the tags wait for the owner | 975ef84 | 2026-12-25 | gate (G-RELEASE) |
| E-5-013 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.7.1] and [1.7.2]; E-2-031, E-3-014, E-4-047 | written; the tags wait for the owner | 64ad6d6 | 2026-12-25 | gate (G-RELEASE) |
| E-5-014 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.8.0] to [1.12.1]; E-2-035, E-3-015, E-4-054 | written; the tags wait for the owner | 1.12.1 | 2026-12-26 | gate (G-RELEASE) |
| E-5-015 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.12.2]; E-2-038, E-3-016, E-4-057 | written; the tags wait for the owner | 1.12.2 | 2026-12-26 | gate (G-RELEASE) |
| E-5-016 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.13.0]; E-2-039, E-3-017, E-4-058 | written; the tags wait for the owner | 1.13.0 | 2026-12-26 | gate (G-RELEASE) |
| E-5-017 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.14.0]; E-2-040, E-3-018, E-4-059 | written; the tags wait for the owner | 1.14.0 | 2026-12-26 | gate (G-RELEASE) |
| E-5-018 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.15.0]; E-2-041, E-3-019, E-4-060 | written; the tags wait for the owner | 1.15.0 | 2026-12-26 | gate (G-RELEASE) |
| E-5-019 | RL-03 to RL-08 | all | `CHANGELOG.md` [1.16.0]; E-2-042, E-3-020, E-4-061 | written; the tags wait for the owner | 1.16.0 | 2026-12-31 | gate (G-RELEASE) |
| E-6-001 | DP-01, DP-08, DP-10 | all | the private preview's list of files with their sha256, against `docs/` and the drafts | 313 of 313 files are the same | ee65783 | 2026-12-23 | pass |
| E-6-002 | DP-02 | - | `plan.md` THE RUNBOOK | GitHub Pages: two settings, written down | - | 2026-12-23 | n/a (nothing of ours runs there) |
| E-6-003 | DP-03 | all | the preview opens only for its owner | the same files pass on a local server and inside a restricted frame; nobody has walked through the preview yet | - | 2026-12-23 | fail |
| E-6-004 | DP-05 | all | a page that shows nothing, committed in a throwaway clone; `git revert`, build, unit tests | the same tree as before, after 1.0 s | 3533e50 | 2026-12-22 | pass |
| E-6-005 | DP-04, DP-06 | - | no data to move; the security check is RL-08 | nothing to do | - | 2026-12-23 | n/a (see the profile) |
| E-6-006 | DP-07, DP-09 | all | - | nothing is public | - | 2026-12-23 | gate (G-PROD) |
| E-6-007 | DP-07, DP-09 | all | the public addresses, asked without a login; the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/` | the repository and `CREDITS.md` answer 200, the private history 404; 268 of 268 files are the same, 68 seconds after the push | 7cdde9c | 2026-12-23 | pass |
| E-6-008 | DP-03 | R-02, R-03, R-07 | the public page in Chromium and WebKit, 1440 by 789 and 390 by 844: the timeline, a lecture at a slide, Home | 16 checks, 0 failed, no missing file | 7cdde9c | 2026-12-23 | pass |
| E-6-009 | DP-02 | - | the settings of GitHub Pages through its interface | the login may not switch them on for this repository; the page stands as a copy in the owner's site instead (`plan.md` THE RUNBOOK) | - | 2026-12-23 | gate (G-CI) |
| E-6-010 | DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/` | 305 of 305 files are the same | 645510b | 2026-12-23 | pass |
| E-6-011 | DP-07, DP-09 | all | the same after the copy of 1.2.0 | 305 of 305 files are the same | 8fb82c7 | 2026-12-23 | pass |
| E-6-012 | DP-03 | R-02, R-03, R-07, R-10, R-18 | the public page in Chromium and WebKit | 28 checks each, 0 failed; 21 and 14 walks through lectures, readings, assignments and projects, 0 covered words | 8fb82c7 | 2026-12-23 | pass |
| E-6-013 | DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/` | 561 of 561 files are the same | 2d54fa2 | 2026-12-24 | pass |
| E-6-014 | DP-03 | R-02, R-03, R-07, R-10, R-18 | the public page in Chromium and WebKit | 28 checks each, 0 failed | 2d54fa2 | 2026-12-24 | pass |
| E-6-015 | DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/` | 570 of 570 files are the same for 1.5.0, 570 of 570 for 1.6.0 | 4553e1a | 2026-12-24 | pass |
| E-6-016 | DP-03 | R-02, R-03, R-07, R-10, R-18, R-19 | the public page in Chromium and WebKit, with the statement and the first slide of every lecture; the README and the credits on GitHub | 75 checks in Chromium and 73 in WebKit, 0 failed | 4553e1a | 2026-12-24 | pass |
| E-6-017 | DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/` | 570 of 570 files are the same | 975ef84 | 2026-12-25 | pass |
| E-6-018 | DP-03 | R-02, R-03, R-07, R-10, R-18 to R-20 | the public page in Chromium and WebKit, with a click and a tap beside a reading, an assignment, a project and the statement on a lecture | 101 checks in Chromium and 99 in WebKit, 0 failed | 975ef84 | 2026-12-25 | pass |
| E-6-019 | DP-03 | - | what a site reads when somebody shares the link there | the title, the description and the picture of 1200 by 630 pixels are at their addresses; no `robots.txt` forbids them | 975ef84 | 2026-12-25 | pass |
| E-6-020 | DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`, for 1.7.1 and for 1.7.2 | 570 of 570 files are the same, both times | 64ad6d6 | 2026-12-25 | pass |
| E-6-021 | DP-03 | R-02, R-03, R-07, R-10, R-17 to R-20 | the public page in Chromium and WebKit; every new source line and the card About | 179 checks in Chromium and 177 in WebKit, and 105 pictures in each, 0 failed; the new lines are there | 64ad6d6 | 2026-12-25 | pass |
| E-6-022 | DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`, after each of the versions 1.8.0 to 1.12.1 | the same for every file, each time; for 1.12.0 and 1.12.1 565 of 565 | 1.12.1 | 2026-12-26 | pass |
| E-6-023 | DP-03 | R-02, R-03, R-07, R-10, R-18 to R-23 | the public address of 1.12.0: every slide with all its steps on phones of 390 by 664, 360 by 560, 750 by 342 and 932 by 430, in WebKit and in Chromium; twelve parts of the browser test there: `flow`, `wording`, `board`, `touch`, `captions`, `code`, `links1` to `links3`, `misses`, `projects`, `staff` | 443 of 443 slides whole and readable on each; 835 checks in Chromium and 757 in WebKit, 0 failed; one error in the script, see E-4-056 | 1.12.0 | 2026-12-26 | pass |
| E-6-024 | DP-03, DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`; Lecture 0 there in Chromium and WebKit, on a computer and on a phone | 565 of 565 files are the same; all 21 slides open at their address in both engines on a computer and on a phone, none shows a weight or a letter, the two old addresses open the lecture: 264 checks, 0 failed | 1.12.2 | 2026-12-26 | pass |
| E-6-025 | DP-03, DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`; the way from the card to the citation, and the button on GitHub | 565 of 565 files are the same; from the card to the citation in Chromium and WebKit on four screens, 21 checks each, 0 failed; the button on GitHub gives the same text, also as BibTeX | 1.13.0 | 2026-12-26 | pass |
| E-6-026 | DP-03, DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`; the licence on the card and on GitHub | 565 of 565 files are the same; in Chromium and WebKit 24 checks each, 0 failed; GitHub names CC-BY-4.0 | 1.14.0 | 2026-12-26 | pass |
| E-6-027 | DP-03, DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`; both licences on the card and on GitHub | 565 of 565 files are the same; in Chromium and WebKit 34 checks each, 0 failed; GitHub names CC-BY-4.0 and MIT | 1.15.0 | 2026-12-26 | pass |
| E-6-028 | DP-03, DP-07, DP-09 | all | the sha256 of every file at https://pivezhan.github.io/csc4110/ against `docs/`; the game at its address, in a frame, and as the readers of three networks see it | 572 of 572 files are the same; in Chromium and WebKit 36 checks each, 0 failed | 1.16.0 | 2026-12-31 | pass |
| E-7-001 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK | clone, build, test, look and revert were all run by hand (E-3-001, E-6-004); going public was not | ee65783 | 2026-12-23 | pass |
| E-7-002 | OP-02 | R-02, R-14 | the player with cdn.jsdelivr.net blocked, then open again; the page without its script | "The Python runtime could not be loaded here. The code still shows; run it in a terminal."; the next Run works; without the script the page is a list of all lectures | ee65783 | 2026-12-23 | pass |
| E-7-003 | OP-03 | all | a clone from GitHub against the local repository | the same tree 40e3f98 | ee65783 | 2026-12-23 | pass |
| E-7-004 | OP-04 to OP-06 | - | `devops/PROFILE.md` §5 | no secret, no account, no log | - | 2026-12-23 | n/a (see the profile) |
| E-7-005 | OP-07 | R-14 | `devops/ci.yml`, schedule | the audit is due every Monday; it starts with the workflow | - | 2026-12-23 | gate (G-CI) |
| E-7-006 | OP-09 | R-08 | as in stage 2 | E-2-003 | ee65783 | 2026-12-23 | pass |
| E-7-007 | OP-10 | all | - | no public version yet | - | 2026-12-23 | gate (G-PROD) |
| E-7-008 | OP-01, OP-08, OP-10 | all | `plan.md` THE RUNBOOK, "A change goes out" | run once: a stranger can clone and build the repository (E-3-008), the page is at its address (E-6-007); how a change goes out is written new | 7cdde9c | 2026-12-23 | pass |
| E-7-009 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | done twice as written, for 1.1.0 and 1.2.0 | 8fb82c7 | 2026-12-23 | pass |
| E-7-010 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | done three times as written, for 1.2.1, 1.3.0 and 1.4.0 | 2d54fa2 | 2026-12-24 | pass |
| E-7-011 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | done twice as written, for 1.5.0 and 1.6.0 | 4553e1a | 2026-12-24 | pass |
| E-7-012 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | done once as written, for 1.7.0 | 975ef84 | 2026-12-25 | pass |
| E-7-013 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | done twice as written, for 1.7.1 and 1.7.2 | 64ad6d6 | 2026-12-25 | pass |
| E-7-014 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | 1.9.1 was at the address 19 min after the owner had not found the game, 1.9.2 54 min after the remark about the phones; no version had to be taken back | 1.12.1 | 2026-12-26 | pass |
| E-7-015 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | followed as written; nothing new to write down | 1.12.2 | 2026-12-26 | pass |
| E-7-016 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | followed as written; nothing new to write down | 1.13.0 | 2026-12-26 | pass |
| E-7-017 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | followed as written; the README of the owner's site now says that its licence does not cover the copy | 1.14.0 | 2026-12-26 | pass |
| E-7-018 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | followed as written; nothing new to write down | 1.15.0 | 2026-12-26 | pass |
| E-7-019 | OP-01, OP-08 | all | `plan.md` THE RUNBOOK, "A change goes out" | followed as written; `README.md`, Share the board game, says how its pictures are taken again | 1.16.0 | 2026-12-31 | pass |
| E-8-001 | M-01 | R-10 to R-13 | `plan.md` TARGET, the table of numbers | first view under 1 MB (E-4-001); 14 screens and WCAG (E-4-002, E-4-003); frames E-4-013; seconds E-4-014; Firefox: no signal yet | ee65783 | 2026-12-23 | pass |
| E-8-002 | M-02, M-03 | - | `devops/PROFILE.md` §5 | no server of ours | - | 2026-12-23 | n/a (see the profile) |
| E-8-003 | M-04, M-09 | all | the table below | first row | ee65783 | 2026-12-23 | pass |
| E-8-004 | M-05, M-08 | all | `git log`; `CHANGELOG.md` | nothing is released, so nothing was found after a release. Before it: 12 findings of the first reader, 8 of the second, titles larger than their books and arrowheads lost in three lectures; stage 4 should have caught them; its tests now catch all but the jerk of the large photo and the folder missing in the README, which were checked by hand | ee65783 | 2026-12-23 | pass |
| E-8-005 | M-06 | - | first values of the trend | largest function 25 branches; 29 of 29 faults caught; 1 false alarm | ee65783 | 2026-12-23 | pass |
| E-8-006 | M-07 | all | the owner looks at the preview | not answered yet; the answers become T-2 | - | 2026-12-23 | gate (G-SCOPE) |
| E-8-007 | M-10 | all | `plan.md` THE TASKS | T-1.1 for the workflow; the phone in T-2, the screen reader in T-4 | ee65783 | 2026-12-23 | pass |
| E-8-008 | M-04, M-05, M-08, M-10 | R-07, R-17 | the table below; E-2-015 | the shifted meanings of 1.0.0 were found and corrected before the page was at its address, but after the repository was public; stage 2 should have caught them, so new wording is now compared before it goes out (`plan.md` RULES THAT BIND) | 7cdde9c | 2026-12-23 | pass |
| E-8-009 | M-04, M-05, M-08, M-10 | R-10, R-18 | the table below; E-4-023 to E-4-025 | covered words were seen on the page, and the measurement for them found the empty first page. Stage 4 should have caught both: its tests looked at 14 screens and only at rest. Now they also look at every frame on 9 screens and on every way through the page, at 165 window sizes and at every text below a picture | 8fb82c7 | 2026-12-23 | pass |
| E-8-010 | M-04, M-05, M-08, M-10 | R-07, R-10, R-17, R-18 | the table below; E-4-030 to E-4-033 | double bullets in the view for phones and a cap on the face of the coach were seen on the page. Stage 4 should have caught both: its tests looked at words, not at bullets and faces. `bullets` now counts the signs; faces and strips are measured by hand before a release that changes drawings | 2d54fa2 | 2026-12-24 | pass |
| E-8-011 | M-04, M-05, M-08, M-10 | R-07 | the table below; E-4-036 | the floor plan was too plain: bare boxes without a door, and three bedrooms, although the client on the same slide asks for five. The small house on the title slide, too, had no front door, and its halves were not connected. The review of the pictures for 1.4.0 had looked at each object, not at whether the drawing agrees with its own words | 61eb393 | 2026-12-24 | pass |
| E-8-012 | M-10 | R-19 | the public page and the repository, read for the AI models in them | they were not named clearly. Until 1.5.0 only the card About said "OpenAI's image model" and "Claude", without a version, and `README.md` said nothing, although the course asks its students for exactly this statement. `tools/check.py` now fails when a model is missing on the page, in a lecture, in `README.md` or in `CREDITS.md` | 4553e1a | 2026-12-24 | pass |
| E-8-013 | M-04, M-05, M-08, M-10 | R-20 | the table below; E-4-041 | a click beside an open page did nothing. Until 1.6.0 only the Home icon and Escape led away, both to the first page, and the statement closed the lecture that it was opened from. No requirement had said how a page closes; R-20 does | 975ef84 | 2026-12-25 | pass |
| E-8-014 | M-08, M-10 | R-10, R-16 | the table below; E-4-042, E-4-043 | found while R-20 was tested, reported by nobody: since 1.2.0 no project showed its words in very tall windows. The words wait until no picture is in their way, and there a picture stays close to them for good. Stage 4 should have caught it: its upright screens ended at 768 by 1024, and its tests judged the words that show, never the ones that do not | 975ef84 | 2026-12-25 | pass |
| E-8-015 | M-10 | R-17, R-18 | the table below; E-2-030, E-4-049 | R-17 stood as met since 1.0.0, but only Lectures 1 to 6 had been read for their sources (E-2-023). A slide could name the literature and still not say whose example it retells. `tools/check.py` now looks at the first slide of every lecture that follows somebody. The words on the edges were seen by chance on a photo of the public page | 64ad6d6 | 2026-12-25 | pass |
| E-8-016 | M-04, M-05, M-08, M-10 | R-21 | the table below; E-2-032 to E-2-034 | R-21 is new: R-17 asks for a source, and the owner wants words and drawings of the page's own as well. Runs of four words are enough to be looked at now, and every drawing is compared by eye | 1.12.0 | 2026-12-26 | pass |
| E-8-017 | M-04, M-05, M-08, M-10 | R-02, R-10, R-22, R-23 | the table below; E-4-050 to E-4-055 | the owner did not find the new game, saw nothing on a slide on a phone, and expected a click to show the requirement on the board. Stage 4 should have caught the phone: its tests looked for words that are cut off, never at their size | 1.12.0 | 2026-12-26 | pass |
| E-8-018 | M-08, M-10 | all | E-2-037 against what the tests had said | every test was green, and fresh eyes still found numbers that did not say what their source says, drawings that showed something else than their words, and signs on the home page that opened the wrong thing when a visitor went straight to them. What a script can measure is a check now; the rest needs readers before a release | 1.12.0 | 2026-12-26 | pass |

## Open gaps and failures

| id | stage | what failed or is missing | debugging task / regression test opened | owner decision needed? |
|---|---|---|---|---|
| E-1-009 | 1 | no drawing of the messages between page and lecture | drawn, E-1-010 | no |
| E-2-008 | 2 | broken addresses raised an error | fixed in 13db477, test in `flow` | no |
| E-3-005, E-4-005 | 3, 4 | the workflow has not run; Firefox is untested | T-1.1 | yes, G-CI |
| E-6-003 | 6 | nobody has walked through the preview | T-2 | yes, the owner looks |
| E-7-005 | 7 | nothing watches the two test packages between runs | T-1.1; the audit is in the workflow | yes, G-CI |
| E-4-010 | 4 | titles larger than their books | fixed in 5040b53, test in `sizes` | no |
| E-2-010, E-2-012 | 2 | what two readers found | fixed, E-2-011 and E-2-013 | no |
| E-2-015 | 2 | new wording had shifted the meaning of 31 slides | fixed in e4f1546, E-2-016; a rule in `plan.md` | no |
| E-2-017 | 2 | no pull request can be opened from this computer | T-1.1 | yes, G-CI |
| E-4-023 | 4 | pictures and people lay on words | fixed in 1.2.0; parts `words1` to `words4`, `ways1` to `ways3`, `windows1`, `windows2`, `people` | no |
| E-4-024 | 4 | an empty first page on some phones held sideways | fixed in 1.2.0; parts `windows1`, `windows2`, `captions` | no |
| E-4-025 | 4 | long texts below the pictures reached into names | fixed in 1.2.0; part `captions` | no |
| E-4-030 | 4 | every bullet twice on iPhones | fixed in 1.2.1; part `bullets` | no |
| E-4-032 | 4 | objects on faces | fixed in 1.4.0; measured by hand before a release that changes drawings | no |
| E-4-033 | 4 | empty strips on phones | fixed in 1.4.0; measured by hand before a release that changes drawings | no |
| E-4-043 | 4 | no words beside the projects in very tall windows | fixed in 1.7.0; `sizes1` to `sizes3` also look for words that do not show, on two larger upright screens more | no |
| E-2-030 | 2 | Lectures 17, 21 and 24 without the names of what they follow | fixed in 1.7.1; a unit test looks for the names | no |
| E-4-048 | 4 | the browser test looked too early, and clicked where a word was cut off | fixed in the test | no |
| E-4-049 | 4 | words of five drawings on the edge of their boxes | fixed in 1.7.2; measured by hand before a release that changes drawings | no |
| E-4-051 | 4 | words too small on phones, slides like cards on phones held sideways | fixed in 1.9.2; parts `readable` and `steps`, a unit test for every drawing | no |
| E-4-055 | 4 | a browser showed the version before the newest one | fixed in 1.9.1; a unit test looks at every address | no |
| E-4-056 | 4 | an error in the script after a hundred slides in ten seconds | fixed in 1.12.1; part `keys` runs through a lecture five times | no |
| E-2-034 | 2 | the second reading came after the release of the new words, not before it as `plan.md` asks | what it found is repaired; since 1.11.2 repaired slides are read before a release | no |
| E-2-037 | 2 | mistakes and drawings that no test can see | repaired in 1.12.0; each repaired slide was read once more by somebody else | no |
| E-4-061 | 4 | WebKit drew 30 frames a second, so part `ways3` counted too few of them in one change of view | version 1.15.0 gives the same there; run that part again before the next release | no |
| E-6-009 | 6 | a merge does not reach the page by itself; the copy is made by hand | the runbook | yes, G-CI |

## The four keys (stage 8 appends one row per run; Lecture 20)

| Run | Deployment frequency | Lead time for changes (commit → production) | Change failure rate | Time to restore |
|---|---|---|---|---|
| 1 | 1 to the private preview, 0 to production | 3 h 12 min from the first commit to the preview | 0 of 1 | 1.0 s, rehearsed (E-6-004) |
| 2 | 1 to production (1.0.1) | 6 min from the commit to the address | 0 of 1; 1.0.0 was corrected before it got there (E-2-015) | not needed |
| 3 | 1 to production (1.1.0) | 17 s from the commit to the push of the copy | 0 of 1 for the briefs; the faults E-4-023 to E-4-025 were already public | see run 4 |
| 4 | 1 to production (1.2.0) | 4 min from the merge to the address | 1.0.1 had the faults E-4-023 to E-4-025, so 1 of 3 releases so far needed a later fix | 4 h 6 min from the owner's remark to the address |
| 5 | 3 to production (1.2.1, 1.3.0, 1.4.0) | 1 to 2 min from the merge to the address | 1.3.0 had objects on faces (E-4-032), so 2 of 6 releases so far needed a later fix | 1 h 8 min from the report about the coach to the address |
| 6 | 2 to production (1.5.0, 1.6.0) | 48 s and 1.4 min from the merge to the address | 1.4.0 and 1.5.0 needed no repair, so 2 of 8 releases so far needed a later fix | not needed; 1 h 9 min from the report about the floor plan to the address, 1 h 8 min for the names of the models |
| 7 | 1 to production (1.7.0) | 71 s from the merge to the address | 1.2.0 to 1.6.0 had the fault E-4-043, so 3 of 9 releases so far needed a later fix | 1 h 9 min of work from the report to the address |
| 8 | 2 to production (1.7.1, 1.7.2) | 56 s and 63 s from the merge to the address | the missing names and the words on the edges were public since 1.0.1; no release broke anything new, so still 3 of 11 releases needed a later fix | 42 min from the question to the address |
| 9 | 10 to production (1.8.0 to 1.12.1) | 52 to 68 s from the push to the address for 1.11.0 to 1.12.1 | 1.8.0 had slips in its new words (E-2-034), 1.9.0 did not show at once (E-4-055), and in 1.10.0 one arrow led elsewhere than it said (E-2-037), so 6 of 21 releases so far needed a later fix | 19 min from the remark about the game to the address, 54 min for the phones |
| 10 | 1 to production (1.12.2) | 51 s from the push to the address | 1.12.1 needed no repair, so still 6 of 22 releases needed a later fix | not needed |
| 11 | 1 to production (1.13.0) | 51 s from the push to the address | 1.12.2 needed no repair, so still 6 of 23 releases needed a later fix | not needed |
| 12 | 1 to production (1.14.0) | 52 s from the push to the address | 1.13.0 needed no repair, so still 6 of 24 releases needed a later fix | not needed |
| 13 | 1 to production (1.15.0) | 62 s from the push to the address | 1.14.0 needed no repair, so still 6 of 25 releases needed a later fix | not needed |
| 14 | 1 to production (1.16.0) | 61 s from the push to the address | 1.15.0 needed no repair, so still 6 of 26 releases needed a later fix | not needed |

## X-LOG (one entry per run, newest last; P-LOG writes it and copies it to `plan.md`)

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
