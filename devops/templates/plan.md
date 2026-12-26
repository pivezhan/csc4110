# RUN BOOK: <project>, opened <date>

Read this section to run the next increment. The fine-grained record is the X-LOG at the end; the run
instructions and the callable blocks are `prompt.md`; the engine the blocks call is `devops/LOOP.md`. Where
this file and `prompt.md` disagree, this file governs. Where either disagrees with `devops/`, this file
governs and the disagreement is written here under RULES THAT BIND.

## How a cycle runs

1. Read THE TASKS below and the CURRENT RUN block at the head of `prompt.md`.
2. Execute the run with the callable blocks `prompt.md` names (P-TAILOR when needed, then P-PLAN, P-CODE,
   P-BUILD, P-TEST, P-RELEASE, P-DEPLOY, P-OPERATE, P-MONITOR), one stage file of `devops/stages/` at a time.
3. Close the run with P-LOG: tick the task items here, append an X-LOG entry here, rewrite the CURRENT RUN
   block in `prompt.md`, mirror it in `devops/STATE.md`, stage the changes (no commit without the owner
   unless RULES THAT BIND says otherwise).
4. A human gate (G-... below) is never closed by the loop; the item waits and the run continues with what
   does not depend on it.

---

## TARGET

<What is being built, for whom, where it runs, what "in production" means for it (a URL, a package index,
an app store, a device). The quality attributes that matter and their numbers (Lecture 02, non-functional
requirements): response time, availability, data retention, accessibility, cost.>

## THE REQUIREMENTS (or a pointer to where they live)

| R-id | Requirement (one sentence, testable) | Kind (functional / non-functional) | Acceptance test (what a user does and sees) | Status |
|---|---|---|---|---|
| R-01 | | | | open |

## THE TASKS

One task is one increment unless it says otherwise. A task names the requirement ids it serves.

- [ ] T-1 <task> (R-01, R-02)
- [ ] T-2 <task> (R-03)

## THE HUMAN GATES

| Gate | Question | Status |
|---|---|---|
| G-SCOPE | which requirements enter the first increment | open |
| G-ARCH | the architectural style and the external dependencies | open |
| G-SECRET | where credentials live and who rotates them | open |
| G-RELEASE | the version scheme and who approves release notes | open |
| G-PROD | who approves a production deployment and a rollback | open |
| G-DATA | what user data may be deleted, migrated or exported | open |

## RULES THAT BIND

- The evidence rule and the traceability rule of `devops/LOOP.md` §3 and §4.
- Branching, commits and reviews as `CONTRIBUTING.md` states (stage 2 reads it).
- <project-specific rules: licence, data handling, coding standard, no secrets in git, commit only on
  the owner's word, etc.>

## WHAT THE RECORD SUPPORTS AND WHAT IT DOES NOT

<What is verified and where (tests, CI runs, deployments) and what is still a claim.>

## X-LOG

| X-id | Date | Run | Increment | What closed | What stayed open and why | Next increment |
|---|---|---|---|---|---|---|
| X001 | | 0, the setup run | P-TAILOR | | | |
