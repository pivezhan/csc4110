# The loop prompt: the page of CSC 4110 (opened 2026-12-22)

This file is rewritten at the end of every run. The CURRENT RUN block is replaced with the next run's
items, taken from THE TASKS in `plan.md`; the blocks below it change only when `plan.md` changes them.
`plan.md` governs where the two disagree. The stage files under `devops/stages/` define what each block
does; this file only names them and binds them to this project.

---

## CURRENT RUN (rewrite this block at the end of every run)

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

---

## TARGET

One static web page that shows what CSC 4110 covered in Fall 2026: the semester as a timeline, and behind
every stop its lecture, its reading and its assignment. Production is the folder `csc4110` of the owner's site, a copy
of `docs/` on `main` (`plan.md`, THE RUNBOOK).

## RULES THAT BIND

- `plan.md` RULES THAT BIND, and `devops/LOOP.md` §3 (evidence), §4 (traceability), §6 (context budget), §7 (gates),
  §8 (on failure).
- `devops/PROFILE.md` is the only source of tool commands; a missing binding is a question, not a guess.

## THE CALLABLE BLOCKS

Each block is one stage file. Load the file, run its checks in table order, write the evidence, meet its exit
criteria, then load the next.

**P-TAILOR** (`devops/stages/00_TAILOR.md`). Read `plan.md` and this file; fill `devops/PROFILE.md`; assign
`R-` ids; bind every tool; list the checks that do not apply with their reasons; append the project notes to
each stage file; record the hashes of the two files the profile was derived from.

**P-PLAN** (`devops/stages/01_PLAN.md`). The increment's requirements made testable, the acceptance tests
written in the user's words, the design read or drawn (UML), the architectural rule stated, each pattern
named with its roles and its cost, SOLID checked on the design; G-SCOPE and G-ARCH put before the owner.

**P-CODE** (`devops/stages/02_CODE.md`). A branch per task; small commits with messages that say why; the
code read against the diagram and the pattern roles; the smell dictionary and the linter run; the type
checker; the secret scanner; a pull request with the review checklist answered by a reviewer that is not the
author of the code (a second session counts, the same session does not).

**P-BUILD** (`devops/stages/03_BUILD.md`). Fresh clone, the documented install, one build command, pinned
dependencies, the dependency audit, the same build in CI on every push and pull request.

**P-TEST** (`devops/stages/04_TEST.md`). The four levels; inputs chosen by partition and boundary; the unit
tests' shape; coverage measured with its criterion and the uncovered lines read; TDD for the fix of every
fail; the dynamic checks (profiler, memory, fuzz) the profile binds; the security tests for the risk profile.

**P-RELEASE** (`devops/stages/05_RELEASE.md`). Every required check green on `main`; the version, the tag,
the changelog entry, the artifact built once and hashed; the security gate; G-RELEASE.

**P-DEPLOY** (`devops/stages/06_DEPLOY.md`). The same artifact to staging, the smoke tests, the migration
rehearsed with its down path, the rollback rehearsed; production only through G-PROD, one increment at a
time (any rolling, blue/green, canary or flag strategy the profile names is an addition to the course's
rollback, recorded as such).

**P-OPERATE** (`devops/stages/07_OPERATE.md`). The runbook current (start, stop, restore, rotate, roll back),
secrets out of the repository and rotated on schedule, backups taken and one restore proven, the incident
path written.

**P-MONITOR** (`devops/stages/08_MONITOR.md`). Logs, metrics and alerts answering the requirements' numbers;
the four keys for this run; every finding turned into a task in `plan.md` THE TASKS for the next increment.

**P-LOG** (`devops/stages/09_LOG.md`). In this order: the traceability matrix complete or every gap
explained; tick the items in `plan.md` THE TASKS; append the X-LOG entry in `plan.md` and `devops/STATE.md`;
rewrite the CURRENT RUN block above and its mirror; stage the changed paths (no commit without the owner
unless `plan.md` RULES THAT BIND grants it).

## THE PROMPT BLOCK (paste this to start a run)

> Read `plan.md` (RUN BOOK, THE TASKS, THE HUMAN GATES) and the CURRENT RUN block of `prompt.md`. If
> `devops/PROFILE.md` is missing or older than those two files, run P-TAILOR. Then run P-PLAN, P-CODE,
> P-BUILD, P-TEST, P-RELEASE, P-DEPLOY, P-OPERATE and P-MONITOR, one stage file at a time, check by check,
> with evidence in `devops/STATE.md`. Put every open human gate before the owner before any step that
> depends on it and continue with the steps that do not. Close with P-LOG. Load no reference file except the
> section a check names.

## OPERATOR NOTES

- Never make anything public, and never close a gate, on your own word.
- The lectures say what was taught. A check that asks for other content is a question to the owner.
- Run the tests in parallel; the browser tests start one process per part.
