# The loop prompt: <project> (opened <date>)

This file is rewritten at the end of every run. The CURRENT RUN block is replaced with the next run's
items, taken from THE TASKS in `plan.md`; the blocks below it change only when `plan.md` changes them.
`plan.md` governs where the two disagree. The stage files under `devops/stages/` define what each block
does; this file only names them and binds them to this project.

---

## CURRENT RUN (rewrite this block at the end of every run)

| Field | Value |
|---|---|
| Run | 1, opened <date> |
| Increment | T-1 (R-01, R-02) |
| Entry state | no CI yet; no deployment; `devops/PROFILE.md` not yet written |
| Items for this run | P-TAILOR; then the eight stages on T-1 with the standard checks; stage 6 ends at staging until G-PROD is answered |
| Human gates to put before the owner at the start of the run | G-SCOPE (the first increment), G-ARCH, G-SECRET |
| Stop when | T-1's requirement rows are complete in `devops/STATE.md` or every gap is written with its reason; then P-LOG |

Previous runs:

| Run | Done | Record |
|---|---|---|
| 0, the setup run | | plan.md X001 |

---

## TARGET

<Copied from `plan.md` TARGET, one paragraph.>

## RULES THAT BIND

- `plan.md` RULES THAT BIND, and `devops/LOOP.md` §3 (evidence), §4 (traceability), §6 (context budget), §7 (gates), §8 (on failure).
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

- <What the owner wants the loop to know that no file says: the deadline, the demo, the one thing that
  must not break.>
