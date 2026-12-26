# devops/: a DevOps loop for vibe-coded projects, built from CSC 4110's lectures 00 to 20

A set of markdown files that an assistant runs as a loop over a software project: plan, code, build, test,
release, deploy, operate, monitor, and back to plan, one increment per run, until the task list is empty and
monitoring is quiet. Every check in it stands on a slide of the course and names the slide; every "drawback
of vibe coding" that a lecture names on its closing slide has the check that answers it. The loop plugs
into the `plan.md` / `prompt.md` run-book idiom: the project's `plan.md` holds the tasks and the human gates,
its `prompt.md` holds the CURRENT RUN block and names the callable blocks, and this directory is what the
blocks execute.

## Install into a project

1. Copy this directory into the project root as `devops/`.
2. If the project has no `plan.md` and `prompt.md`, copy `devops/templates/plan.md` and
   `devops/templates/prompt.md` to the root and fill TARGET and THE TASKS. If it has them already, append the
   P-blocks of `devops/templates/prompt.md` to its `prompt.md` and point its run book at `devops/LOOP.md`.
3. Paste the prompt block (`LOOP.md` §9, also at the foot of `templates/prompt.md`). The first run executes
   P-TAILOR (`stages/00_TAILOR.md`), which reads the two files, writes `PROFILE.md` (the tool bindings, the
   requirements' ids, the design inventory, the checks that do not apply) and appends a project-notes block to
   each stage. From then on each run is P-PLAN to P-MONITOR, then P-LOG.

Nothing in the generic body of a stage file is edited for a project; the project's specifics live in
`PROFILE.md` and in the notes block at the foot of each stage, so a newer copy can replace the
directory without losing them.

## How a run goes

```
plan.md THE TASKS ──► 1 PLAN ─► 2 CODE ─► 3 BUILD ─► 4 TEST ─► 5 RELEASE ─► 6 DEPLOY ─► 7 OPERATE ─► 8 MONITOR ─► 9 LOG ─┐
      ▲                                                                                                                      │
      └────────────────────────────── findings become tasks; the next increment is chosen by L-05 ◄───────────────────────────┘
```

- One run builds one increment (one task, the smallest slice a user could accept).
- A check passes only on evidence: a command and its output, a file and line, a run url (`templates/evidence.md`).
- Every requirement in the increment has one cell per stage in the traceability matrix (`STATE.md`); P-LOG
  refuses to close a run with an empty, unexplained cell.
- A human gate (scope, architecture, secrets, release, production, data) is never closed by the loop.
- A failed check becomes a debugging task (stage 2, table D), a regression test and an X-LOG line, never a
  workaround.
- When the task list is empty and monitoring raised nothing, the loop idles; it resumes on a new task, an
  answered gate or a monitor finding.

## The files

| File | What it is | Loaded |
|---|---|---|
| `LOOP.md` | the orchestrator: the eight stages, the run protocol, the evidence and traceability rules, the gates, the context budget, the prompt block | every run |
| `PROFILE.md` | the project profile P-TAILOR writes: identity, governing files, tool bindings, the increment, n/a checks, design inventory, risk profile | every run |
| `STATE.md` | the ledger: CURRENT RUN mirror, traceability matrix, evidence table, gaps, the four keys, X-LOG | every run (open rows) |
| `stages/00_TAILOR.md` | P-TAILOR: fit the loop to the project from `plan.md` and `prompt.md` | first run; when those files change |
| `stages/01_PLAN.md` | P-PLAN: requirements, the increment, design, patterns and SOLID (Lectures 02 to 08) | stage 1 |
| `stages/02_CODE.md` | P-CODE: branch and commits, code against the spec, static analysis, debugging, review (Lectures 01, 07, 08, 14, 16, 17) | stage 2 |
| `stages/03_BUILD.md` | P-BUILD: fresh clone, one command, the workflow read step by step (Lecture 19, Lab 6) | stage 3 |
| `stages/04_TEST.md` | P-TEST: levels, inputs, unit tests, coverage, TDD, dynamic analysis, security tests (Lectures 09 to 13, 15, 18) | stage 4 |
| `stages/05_RELEASE.md` | P-RELEASE: merge, tag, artifact, changelog, the security gate (Lectures 19, 20, 18) | stage 5 |
| `stages/06_DEPLOY.md` | P-DEPLOY: staging, rehearsed rollback, production through the gate (Lecture 20) | stage 6 |
| `stages/07_OPERATE.md` | P-OPERATE: runbook, backups, secrets, audit, incident path (Lectures 20, 18) | stage 7 |
| `stages/08_MONITOR.md` | P-MONITOR: signals per requirement, the four keys, findings into tasks (Lecture 20) | stage 8 |
| `stages/09_LOG.md` | P-LOG: cross-check, tick, X-LOG, rewrite CURRENT RUN, choose the next increment | end of run |
| `references/vibe_coding_drawbacks.md` | the claims of the closing slides of Lectures 00 to 20, with their sources and the checks that answer them | by row |
| `references/code_smells.md` | Fowler & Beck's 24 smells with a detectable signal, a tool rule, the refactoring and a link; the course's generated-code smells | by group |
| `references/design_patterns.md` | the ten patterns the course teaches in full: problem, roles, eligibility signal, misuse signal, what Python/JS absorbs, cost, link; the eligibility scan; reading generated code back | by pattern |
| `references/solid.md` | the five questions, violation signals, fixes, costs; the five questions on generated code | by letter |
| `references/test_techniques.md` | levels, input selection, the unit test, coverage criteria, TDD, dynamic analysis, as tables | by section |
| `references/security_checks.md` | properties, principles, sessions and secrets, the three attacker tests, OWASP Top 10 mapped to checks, the SSDLC touchpoints | by row |
| `references/ci_cd_checks.md` | CI defined, the practices, the workflow file, the DevOps loop, delivery vs deployment, rollback, the four keys | by section |
| `references/sources.md` | every link, by lecture; what this template added | never whole |
| `templates/plan.md`, `templates/prompt.md` | skeleton run book and prompt file in the course's idiom | once, at install |
| `templates/evidence.md` | the evidence line format and what does not count | when writing evidence |

## The context budget

A run loads `LOOP.md`, `PROFILE.md`, the open rows of `STATE.md`, and one stage file at a time. A reference
file is loaded by the section a check names, never whole; `sources.md` and the lectures are never
loaded. Every stage file is under 300 lines. The budget is in `LOOP.md` §6 and holds because the stage files
are tables of checks, not prose.

## What is from the course and what is added

Everything in a check's Rule column cites a lecture and slide (or two papers of the course that are not on the page,
Lab 6 on GitHub Actions and the rules for contributors, `CONTRIBUTING.md`),
and says in its own words what the slide shows. Whatever no public slide of the course shows is marked
**(added)** where it stands. Among it are Fowler's smell catalogue beyond the smells that the course names;
the OWASP Top 10 rows beyond A01 and A03; decision tables, property-based and mutation testing; staging, the
artifact with its hash, and the scans of libraries, code and secrets before a release; the runbook, backups
and the rotation of secrets; DORA's four keys; and the deployment strategies beyond rollback (rolling,
blue/green, canary, feature flags). Lecture 20 teaches eight phases, continuous delivery against deployment,
infrastructure as code, monitoring and rollback, and names none of those strategies, so a project that uses
one records it as an addition.

The sources of the closing slides are preprints and industry reports of 2025 and 2026, and they will age.
`references/sources.md` records when the links were checked.

## Limits

- The loop grades nothing and publishes nothing; it builds, checks and records. Human gates stay open until a
  person closes them.
- It runs with whatever tools `PROFILE.md` binds; a missing binding is a question, not a guess.
- It contains no project data and no student data; `PROFILE.md` and `STATE.md` are written per project and
  belong to that project's repository, not to this template.
