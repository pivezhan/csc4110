# PROFILE.md: the project profile (written by P-TAILOR, read by every stage)

This file is generated from the project's `plan.md` and `prompt.md` by `stages/00_TAILOR.md`. Every stage
reads its bindings from here instead of guessing. A stage that needs a binding this file leaves empty stops
and asks (G-SCOPE), it does not improvise one. Rewrite this file only through P-TAILOR; record the rewrite
in the X-LOG.

```
tailored: 2026-12-26  from plan.md e5156396ec14 and prompt.md 99f823f77700
```

## 1. Identity

| Field | Value |
|---|---|
| Project | the page of CSC 4110, Software Engineering, Fall 2026 |
| Repository (URL, default branch) | https://github.com/pivezhan/csc4110, public since 2026-12-23, `main` |
| Owner (the human who closes gates) | Dr. Mohammad Pivezhandi, the instructor |
| Kind | web app, static: files only, nothing runs on a server |
| Languages and versions | Python 3.9 or newer for the tools; HTML, CSS and JavaScript (ES2023) in the browser |
| Frameworks | none |
| Runtime, OS, container | the visitor's browser; built on macOS and on ubuntu-24.04 in the workflow; no container |

## 2. The governing files

| What | Where | How the loop reads it |
|---|---|---|
| Run book | `plan.md` | THE TASKS is the backlog; THE HUMAN GATES are the gates; X-LOG is appended by P-LOG |
| Prompt file | `prompt.md` | CURRENT RUN is read at the start and rewritten at the end of every run |
| Requirements | `plan.md` THE REQUIREMENTS | each requirement has a stable id `R-nn` (P-TAILOR assigns them if absent) |
| Design | the two diagrams in `README.md`, What is where | the diagrams the code is read against |
| Install and run | `README.md`, Look at it on your computer; Change something | stage 3 follows it from a fresh clone |
| Contributing rules | `plan.md` RULES THAT BIND; no `CONTRIBUTING.md` | stage 2's branch, commit and review rules |
| Changelog | `CHANGELOG.md` | stage 5 writes the release entry |

## 3. Tool bindings

One row per binding. `cmd` is pasted into evidence lines verbatim. Empty means "not bound": the stage
records `n/a` with the reason in column 4, or asks.

| Binding | cmd / value | Stage | n/a reason, if empty |
|---|---|---|---|
| Package manager, lockfile | `pip`, `requirements-dev.txt` with exact versions, for the tests only | 3 |  |
| Install from clean checkout | nothing to install for the build | 3 |  |
| Build | `python3 tools/build.py` | 3 |  |
| Run locally | `python3 tools/serve.py` | 3, 4 |  |
| Unit tests | `python3 tools/check.py` | 4 |  |
| Integration tests | `python3 tools/browser_test.py chromium flow projects player` | 4 |  |
| System / end-to-end tests | `python3 tools/browser_test.py` (every part); `--draft` for the page with the names of all projects | 4 |  |
| Acceptance tests (the user's wording) | `plan.md` A-01 to A-23; the browser tests walk A-02 to A-04, A-06, A-10, A-11, A-16, A-18, A-20, A-22 and A-23 | 1, 4 |  |
| Coverage: tool, criterion (line, branch), threshold |  | 4 | no threshold: the page's script runs in the browser; what no test reaches is found by placing faults (T-15, T-16) |
| Linter | `ruff check tools`; `node --check docs/page.js`; `actionlint devops/ci.yml` | 2 |  |
| Formatter | `ruff format tools`; `npx prettier@3.10.3 --write docs/page.js docs/page.css docs/lectures/lib/deck.js docs/lectures/lib/deck.css docs/game/game.js docs/game/game.css` | 2 |  |
| Type checker |  | 2 | small untyped scripts; the tests run every function of the build |
| Complexity / smell metrics (radon, lizard, eslint complexity ...) |  | 2 | read by hand, see the smell lines in STATE |
| Static security scanner (bandit, semgrep, CodeQL ...) |  | 2, 5 | no server, no input that is stored; the sinks are listed in N-2-1 |
| Dependency audit (pip-audit, npm audit, osv-scanner ...) | `pip-audit -r requirements-dev.txt` | 3, 5 | the site itself has no dependency |
| Secret scanner (gitleaks, trufflehog, pre-commit hook) | `tools/check.py` test_drafts_and_secrets_are_not_in_git | 2, 5 |  |
| Profiler | frame times in Chromium, by hand | 4 |  |
| Memory / sanitizer / leak check |  | 4 | no manual memory; a lecture is one frame, removed when it closes (test: one lecture at a time) |
| Fuzzer or property-based tester (hypothesis, fast-check, atheris ...) |  | 4 | the only free input is the address; unknown ones are tested |
| CI provider, workflow path | GitHub Actions, `.github/workflows/ci.yml`; the file waits in `devops/ci.yml` until G-CI is answered | 3, 4, 5 |  |
| Required status checks, branch protection on `main` |  | 2, 5 | to set when the workflow is on (G-CI) |
| Artifact (wheel, image, bundle, binary) and registry | `docs/` at a tag | 5 |  |
| Versioning scheme, tag format | Semantic Versioning, `vX.Y.Z` | 5 |  |
| Environments: staging URL, production URL | staging: the owner's private preview; production: https://pivezhan.github.io/csc4110/ | 6 |  |
| Deploy command or workflow | merge into `main`, then copy `docs/` into the folder `csc4110` of the owner's site (`plan.md` THE RUNBOOK) | 6 |  |
| Rollback command | `git revert <commit>`, merge, copy again | 6, 7 |  |
| Database migrations: tool, up and down |  | 6 | no database |
| Secrets store (env, vault, CI secrets) |  | 2, 7 | no secret |
| Backups: what, where, how restored | the repository on GitHub and on the owner's computer; `git clone` | 7 |  |
| Logs: where, format, retention |  | 8 | GitHub Pages keeps none for the owner |
| Metrics and alerts: tool, dashboard URL | the workflow runs; GitHub mails a failure | 8 | no traffic counter: the page collects nothing about its visitors |
| Issue tracker, labels | `plan.md` THE TASKS | 1, 8 |  |

## 4. The increment

| Field | Value |
|---|---|
| Unit of one run | one task id from THE TASKS |
| Definition of done (the team's, from `plan.md` or `CONTRIBUTING.md`) | merged into `main`, workflow green, changelog line written, seen by the owner in the preview |
| Sprint or cadence, if any | none |
| Who reviews a pull request; how many approvals | the owner, one |

## 5. Checks that do not apply to this project

| Check id(s) | Reason (one line, from the project's nature, never from convenience) |
|---|---|
| P-13 | one person and an assistant; no capacity to share out |
| P-18, P-19, P-20 | no classes and no users with roles; the diagram shows files and how they reach each other |
| B-12 | one static site; the environments are the browsers, which T-02 covers |
| T-20 | no compiled code, no threads |
| T-24 to T-28 | no login, no session, no server, no database |
| DP-04 | no data to migrate |
| OP-04, OP-05, OP-06 | no secret, no account, no log |
| M-02, M-03 | no server of ours to time or to trace; course project: the workflow run and the address are the evidence |

## 6. Design inventory (filled by P-TAILOR's scan, kept current by stage 1 and 2)

| Pattern or principle claimed | Roles → files/classes | Diagram that shows it | Why it was chosen (one line) |
|---|---|---|---|
| Single source of truth | the semester → `src/course.json`; every view of the page is built from it | `README.md` | a date or a title changes in one place |
| Observer, as the browser gives it | subject → the lecture in its frame (`deck.js`, `tell`); observer → the page (`page.js`, `message`) | `README.md` | a lecture also works alone and knows nothing about the page |
| Strategy, absorbed by the language | the views → the functions in `VIEW` of `page.js`; each says where every picture belongs | none | a new view is a new function |

Architectural style claimed (Lecture 06): pipes and filters for the build (`src/` through `tools/build.py` into
`docs/`), a client without a server in the browser. The rule between the parts: `docs/*.html` is only written by
the build, the player never names a lecture, and the page and a lecture talk only through messages.

## 7. Risk profile (drives stages 4, 5, 7)

| Question | Answer |
|---|---|
| Personal or sensitive data handled? which? | none about students. The names of the teaching staff, and what the slides themselves show |
| Authentication and authorization? how? | none |
| External services and APIs called? | none on loading. Python on a slide loads Pyodide 0.26.4 from cdn.jsdelivr.net when the visitor presses Run. Readings, videos and PlantUML are links |
| Public network exposure? | static files on GitHub Pages |
| Regulatory or course constraints (FERPA, licence, no student data in git ...) | no student data in git; the name and the repository of a team only after every member agreed; each photo with its licence beside the project; everything of others in `CREDITS.md` |

## 8. Project notes P-TAILOR appended to the stage files

| Stage | Note id(s) at the foot of the stage file |
|---|---|
| 0 to 9 | `N-0-1`, `N-1-1`, `N-2-1`, `N-3-1`, `N-4-1`, `N-5-1`, `N-6-1`, `N-7-1`, `N-8-1`, `N-9-1` |
