# LOOP.md: the DevOps loop that runs a vibe-coded project to production

This file is the orchestrator. A run reads it first, then `PROFILE.md`, then `STATE.md`, then ONE stage file
at a time. Nothing else is loaded until a check in the current stage names it. The project's own `plan.md`
(the run book: tasks, human gates, X-LOG) and `prompt.md` (the CURRENT RUN block and the callable blocks)
govern; this loop is the engine they call. Where this file and the project's `plan.md` disagree, `plan.md`
governs.

## 1. The loop

The eight stages are the eight phases of the DevOps loop taught in Lecture 20 (slide 3): the four of
continuous integration, then the four of continuous delivery, and back to the first. One pass through the
eight is one **run**. A run builds exactly one **increment**: the smallest slice of `plan.md` THE TASKS that
a user could accept (Lecture 04, the sprint goal; Lecture 03, the iteration).

| # | Stage | Callable block | File | Lectures it is built from | Produces |
|---|---|---|---|---|---|
| 0 | Tailor (once per project, again when `plan.md` or `prompt.md` change) | P-TAILOR | `stages/00_TAILOR.md` | all | `PROFILE.md`, the project notes at the foot of each stage |
| 1 | Plan | P-PLAN | `stages/01_PLAN.md` | 02 Requirements, 03 Lifecycle, 04 Agile, 05 UML, 06 Architecture, 07 Design Patterns, 08 SOLID | the increment's spec: requirement ids, acceptance tests, UML, pattern decisions |
| 2 | Code | P-CODE | `stages/02_CODE.md` | 01 Version Control, 07, 08, 14 Static Analysis, 16 Debugging, 17 Code Review | a reviewed branch whose code matches the spec, smell-free, lint-clean |
| 3 | Build | P-BUILD | `stages/03_BUILD.md` | 19 Continuous Integration, Lab 6 | a build that works from a fresh clone, pinned, scripted, run by CI |
| 4 | Test | P-TEST | `stages/04_TEST.md` | 09 Testing, 10 Testing Inputs, 11 Unit Testing, 12 Coverage, 13 TDD, 15 Dynamic Analysis, 18 Security | the suite, green on `main`, with the levels, the inputs, the coverage and the dynamic checks recorded |
| 5 | Release | P-RELEASE | `stages/05_RELEASE.md` | 19, 20 DevOps, 18 | a versioned, tagged, changelogged artifact that passed every gate |
| 6 | Deploy | P-DEPLOY | `stages/06_DEPLOY.md` | 20 | the artifact in staging, then production, with a rollback that was rehearsed |
| 7 | Operate | P-OPERATE | `stages/07_OPERATE.md` | 20, 18 | the runbook, the incident path, secrets and backups in order |
| 8 | Monitor | P-MONITOR | `stages/08_MONITOR.md` | 20 | the signals, the four DORA keys, the findings that become next run's tasks |
| 9 | Log (closes the run) | P-LOG | `stages/09_LOG.md` | the course's own run-book idiom | ticked tasks, the X-LOG entry, the rewritten CURRENT RUN, the next increment |

After stage 9 the loop returns to stage 1 with the next increment. It never ends on its own: it **idles**
when `plan.md` THE TASKS has no open item that is not behind a human gate AND stage 8 raised no finding;
it **resumes** when either changes. That is the infinite loop.

## 2. The run protocol

1. Read `plan.md` (RUN BOOK, THE TASKS, THE HUMAN GATES) and the CURRENT RUN block of `prompt.md`.
2. If `PROFILE.md` is missing, or `plan.md` / `prompt.md` are newer than it, run P-TAILOR first.
3. Run stages 1 to 8 in order. A stage is entered only when the previous stage's **exit criteria** are all
   met or each unmet one is written in `STATE.md` as a gap with its reason. A stage is never skipped;
   a stage with nothing to do records "nothing to do, because ..." as its evidence.
4. Inside a stage, go check by check, in the stage's table order. Every check ends in one of:
   **pass** (with evidence), **fail** (then the stage's "On failure" rule applies), **n/a** (with the reason
   from `PROFILE.md`), or **gate** (the decision is the human's; record it and continue with what does not
   depend on it).
5. Close with P-LOG. The run is not closed until P-LOG has rewritten the CURRENT RUN block for the next run.

## 3. The evidence rule

A check passes only on **evidence**, never on the assistant's reading of its own output. Evidence is one
line in `STATE.md`'s evidence table (format in `templates/evidence.md`): what was checked, the exact command
or the file and line, the result as a number, a hash or a quoted line, and the date. "The tests pass" is a
claim; `pytest -q` printing `84 passed in 3.2s` on commit `a1b2c3d` is evidence. This is the course's rule
against generated code that is "almost right" (Lecture 07, slide 35; Stack Overflow 2025: two developers in
three name it as the top complaint): the assistant that wrote the code does not get to grade it by eye.

## 4. The traceability rule

Every requirement id in the increment appears in `STATE.md`'s traceability matrix with one cell per stage:
the design element (stage 1), the code location (2), the build that contains it (3), the tests that cover it
and their inputs (4), the release that ships it (5), the deployment (6), the runbook entry (7) and the
monitor signal (8). P-LOG refuses to close a run while any cell of an in-scope requirement is empty and
unexplained. This is Lecture 02's rule that a requirement is traceable, applied to the whole loop.

## 5. The vibe-coding rule

Each stage carries the drawback of assistant-written code that its lectures stated on their closing slide
(Lectures 00 to 20), and the check that answers it. The full list, with the
source each lecture cited, is `references/vibe_coding_drawbacks.md`. A stage's checks are not optional
because the code was written quickly; they exist because it was.

## 6. The context budget

Loaded at the start of every run: this file, `PROFILE.md`, `STATE.md` (CURRENT RUN and the open rows only).
Loaded per stage: that stage's file. Loaded per check, only when the check names it: one section of one
reference file (the code-smell dictionary by group, the pattern catalogue by pattern, the test techniques by
technique). Never loaded whole: `references/sources.md`, the lectures. A stage file is kept under 300
lines so that this holds.

## 7. The human gates

The loop never closes a gate. The standing gates of every project (add the project's own in `plan.md`):

| Gate | Decision that is the human's | Where it falls |
|---|---|---|
| G-SCOPE | which requirement enters or leaves the increment | stage 1 |
| G-ARCH | a change of architectural style or a new external dependency | stage 1, 3 |
| G-SECRET | any credential, key or token: its value, its store, its rotation | stage 2, 7 |
| G-RELEASE | the version number and the release notes going out | stage 5 |
| G-PROD | the deployment to production, and any rollback that loses data | stage 6 |
| G-DATA | deleting, migrating or exporting user data | stage 6, 7 |

A gated item waits; the run continues with what does not depend on it; the gate is listed in the CURRENT
RUN block under "Human gates to put before the owner".

## 8. On failure

A failed check is not worked around. It becomes: a debugging task (stage 2's debugging table, Lecture 16),
a regression test (stage 4), and a line in the X-LOG. A failing CI run is fixed or reverted before any
other work (Lecture 19, slide 3: a red build is mended first). A failed deployment is rolled
back first and diagnosed second (Lecture 20).

## 9. The prompt block (paste this to start a run)

> Read `plan.md` (RUN BOOK, THE TASKS, THE HUMAN GATES) and the CURRENT RUN block of `prompt.md`. If
> `devops/PROFILE.md` is missing or older than those two files, run P-TAILOR (`devops/stages/00_TAILOR.md`).
> Then run P-PLAN, P-CODE, P-BUILD, P-TEST, P-RELEASE, P-DEPLOY, P-OPERATE and P-MONITOR, one stage file at a
> time, check by check, recording evidence in `devops/STATE.md` as `devops/templates/evidence.md` prescribes.
> Put every open human gate before the owner before any step that depends on it and continue with the steps
> that do not. Close with P-LOG (`devops/stages/09_LOG.md`). Load no reference file except the section a
> check names.
