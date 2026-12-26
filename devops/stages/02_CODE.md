# Stage 2: P-CODE, a reviewed branch whose code matches the spec

Write the increment on a branch, from the spec of stage 1, and prove that the code is the diagram and not
the shape that the training data makes most likely. The stage ends in a pull request that somebody other than
the author has approved, with every tool that the profile binds run green.

**The drawbacks this stage answers.** Generated code carries a known weakness in 45% of samples (Veracode
2025, cited by Lectures 07, 08, 14 and 17); two developers in three name "almost right" as their top
complaint (Stack Overflow 2025, Lectures 07 and 16). In static analysis the analyser gives the guarantee and
the model triages (Lecture 14, slide 10). In a review, the places that a model marks draw the reviewers' eyes
away from the problem it did not mark (Tufano et al., ICSE'25), and pull requests that only agents reviewed
are merged less often (Chowdhury et al., arXiv'26); "the tool reads the diff; you read the change" (Lecture
17, slide 6). In debugging "the assistant proposes; the proof is still yours" (Lecture 16, slide 6).

Lectures: 01 Version Control, 07 Design Patterns, 08 SOLID, 14 Static Analysis, 16 Debugging, 17 Code Review;
the rules of the course's `CONTRIBUTING.md`. References loaded only when a check names them:
`references/design_patterns.md` (§3), `references/solid.md`, `references/code_smells.md` (one group at a time).

## Entry

Stage 1 exit met: §A-out, §B-out and the diagram exist; `PROFILE.md` §3 binds linter, type checker, secret
scanner; the branch name rule and the review rule are in `PROFILE.md` §4.

## A. The branch and the commits (Lecture 01, CONTRIBUTING)

| id | Check | Rule | Pass |
|---|---|---|---|
| C-01 | One branch per task, named by the rule | L01 slides 34, 50: `main` holds only what works, and everything else waits on a branch of its own; one job per branch; CONTRIBUTING: `taskNumber_initials`, no spaces; the issue comes first and the branch names it | `git branch --show-current` matches the rule; the issue id in CURRENT RUN |
| C-02 | Pull before work, small commits, messages that say why | L01 slides 29, 51: pull every day, so that catching up stays a small step; slide 50: one purpose per commit, quick to read, to check and to take back; slides 12, 20: the message tells a teammate what changed and why ("Add a program that times a kettle", never "stuff"); CONTRIBUTING: no `update`, `final`, `fixed stuff`; choose the lines with `git add -p` instead of sweeping everything in | `git log --oneline main..HEAD`: every subject imperative and specific; no commit mixing two tasks |
| C-03 | Nothing committed that does not belong | L01 slides 23 to 25, 49: sources go in; build output, clutter of editor and system, binaries and secrets stay out, listed in `.gitignore`; a token that is in the history counts as leaked; the secret scanner bound in `PROFILE.md` | `git status --short` clean of ignored kinds; secret scanner `0 findings` on the branch |

## B. The code against the spec (Lectures 05, 07, 08)

| id | Check | Rule | Pass |
|---|---|---|---|
| C-04 | Arrows as drawn | L07 slide 35 and `references/design_patterns.md` §3: every connector of the diagram is in the code with the right owner (composition makes the part, aggregation is handed it, a dependency keeps nothing); the code has no class, method or connector that the diagram lacks | one evidence line per connector; one saying that nothing was invented |
| C-05 | The diagram stays prescriptive | L05 slide 5: the model governs the code beside it, so the code may not drift away from it; a rule in the build finds the forbidden import, for example a view that calls the data layer **(added)** | a fitness test or an import-rule check exists for the increment's module boundary (or the project note says why not) |
| C-06 | Patterns and principles, in the code | L07 slide 35: is there an `if kind ==` inside a creator, a user of a strategy or a state method? has the language absorbed the pattern already (slide 34)? L08 slide 15: one cause of change? added, not edited? promise kept? only what is used? which way does it point? (`references/solid.md`) | the three pattern questions and the five SOLID questions answered on the diff, each with a file and line |
| C-07 | The smell dictionary run | `references/code_smells.md`, one group at a time, on the diff (whole repository only at P-TAILOR); every hit is refactored, or kept with the reason | the metric tools' output kept; one evidence line per hit |
| C-08 | Requirements traced in code | L02 slide 27: each requirement leads back to whoever asked for it and on to its tests; CONTRIBUTING: the pull request closes the issue | each `R-nn` of the increment maps to a function, class or route (traceability column 2) |

## C. Static analysis (Lecture 14)

| id | Check | Rule | Pass |
|---|---|---|---|
| C-09 | Linter, formatter, type checker green on the branch | L14 slide 2: the same checks run on every commit, and a finding blocks the pull request; compilers and type checkers (mypy, Pyright, tsc) are static analyses, too | the bound commands exit 0; findings fixed, not silenced (a suppression needs a comment saying why) |
| C-10 | Read what the tool guarantees | L14 slide 4: sound means that no defect of its kind is missed, complete means that every alarm is real, terminating means that it always answers; a linter gives up soundness, so after a clean run nothing was found, which does not prove that nothing is there | the evidence line names what the tool promises (which class of defect, sound or not) |
| C-11 | The path that sets nothing | L14 slide 6: an `except` that only prints leaves the variable at `None`, and an `if`/`elif` chain without an `else` does the same; one such path is enough | grep the diff for if/elif chains and handlers that assign a variable; each has an else or a default |
| C-12 | Taint: source → sink, sanitized | L14 slide 7: a source is anything a stranger controls (form, header, URL parameter, upload, argument, another service), a sink is any place where it does harm (query, HTML, shell, file path, log); a sanitizer is good for one kind of sink only (parameters for SQL, escaping for HTML) | every new source in the diff followed to its sinks; the SAST tool (`PROFILE.md`) run; `0 findings` or each triaged with the fix |
| C-13 | Generated code scanned with a specification | L14 slide 10: CodeQL alone found 27 of 120 real bugs, and 55 once a model had named the sources and sinks (Li et al., arXiv'25); a model may sort the alarms (Du et al.: 72 to 96% of the false ones filtered, 3 of 45 real bugs lost), but the analyser decides | the project's sources and sinks listed in the project notes and given to the scanner; the triage recorded, never a silent dismissal |

## D. When a check fails: debugging (Lecture 16)

Applies in every stage; it stands here because the fix is code. Six steps in a loop (slide 3), and a failure
later on leads back to an earlier step.

| id | Step | Rule | Evidence |
|---|---|---|---|
| D-01 | Reproduce | make it fail on purpose, every time: the input, what was expected, what came, how often; reduced to the smallest example that still fails | the four lines |
| D-02 | Locate | first where, later why; walk the wrong value back from the line that crashed to the statement that first produced it (slide 2: the crash is at line 200, the fault at line 40) | the file and line of the fault |
| D-03 | Explain | say in one sentence how the fault makes the failure, and why it was written that way; look for its siblings and for what else the change will touch | the sentence |
| D-04 | Prove | a small automated test with that input, run before the fix, red for exactly the predicted reason; if it passes, or fails in another way, the explanation was wrong | the test id and its red output |
| D-05 | Guard | collect the tests around the code you will change and write the missing ones that hold its present behaviour; all green before the edit | the test ids, green |
| D-06 | Fix and check | edit now; the proving test turns green, the guards stay green, the whole suite runs, and the first reproduction is tried again; still failing leads back to D-02, a new failure to D-01; a passing test alone does not say that the bug is gone | the suite's total, the rerun |
| D-07 | The way of searching named | slide 4: read everything, walk back, cross out causes, or halve; know which one you are using and change it when it stalls; halve with an assert that names the stage, with `breakpoint()` or with `git bisect`, and keep these checks as regression tests | which strategy, and the halving checks kept |
| D-08 | Not a patch for the tests | slide 6: a patch that passes the tests is not proof: 29.6% of the plausible ones behave unlike the developer's own fix (Wang et al., arXiv'25); a feeling is a hypothesis, so measure | the proof test (D-04) is the one you watched fail |

## E. The pull request and the review (Lecture 17, the exercise on reviews)

| id | Check | Rule | Pass |
|---|---|---|---|
| C-14 | Push to review, never to `main` | L17 slide 3: every change waits in a pull request until somebody has approved it; CONTRIBUTING: no direct commits, branch protection on | the PR url; branch protection confirmed in `PROFILE.md` |
| C-15 | Sized to be read | L17 slide 5: at most 200 to 400 lines at a time; a large pull request with few comments was not read; split a feature of a thousand lines into steps that build on each other | `git diff --stat main...HEAD` within the limit, or split |
| C-16 | Annotated first | L17 slide 5: the author says which file to read first and why, and finds some of the bugs while doing so; the pull request template: summary, related issue (`Closes #n`), changes, how it was tested, which parts AI wrote; at least two comments of the author's own on the diff | the PR body has every section; the AI-written parts named |
| C-17 | A second reader who is not the author | L17 slides 1 to 3: a second reader sees what the author no longer sees; comment first and run it afterwards; think of the hostile input that no test tries; slide 6: an assistant's review counts as an annotation, and the second reader is you. In a loop that an assistant runs, the reviewer is a separate session that did not write the code and reads the change against the spec | the reviewer named; its review posted |
| C-18 | The nine kinds looked for | L17 slide 3: uneven style; the same check twice; a broken design rule; unsafe calls; unchecked input; security holes; planted code; a requirement misread; exceptions that nobody handles | the review addresses each kind; "none" is a valid answer per kind |
| C-19 | Comments that count | the course's exercise on reviews: a comment stands on its line and says what is wrong, why it matters and what to do instead; it speaks about the code, never about the person; at most two repeat what a tool already reports; at least one asks about security (is the input checked on the server? is a query glued together? does every request prove who is asking? is a secret stored or logged as plain text?) | the comments listed |
| C-20 | The reviewer checks the fix and closes | L17 slide 5: note the bug, talk it over, read the new code, then approve; the reviewer closes the thread, not the author; approval waits until every thread is closed and the check on the latest commit is green | threads resolved by the reviewer; the green check url |
| C-21 | Measured, not ranked | L17 slide 5: the lines read in an hour, the bugs that turn up in it and the bugs per thousand lines judge the process, never a person; 300 to 500 lines an hour at most, and an end after 60 to 90 minutes | the summary comment with lines, minutes, defects |

## Gates

G-SECRET: any new credential the code needs (its store, never its value in the repository). G-ARCH: a new
runtime dependency.

## Exit

The PR approved by a non-author with the CI check green on its last commit; C-04 to C-13 evidence written;
traceability column 2 filled; smells and SOLID decisions recorded. The merge belongs to stage 5 (the release
gate); the branch waits green.

## On failure

A failed check becomes a D-01 line, never a workaround. A red CI check on the PR is fixed before any other
work (Lecture 19). A reviewer comment is answered in its thread with a fix commit or a reason, never closed
by the author.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-2-1 | Branch per task from run 2 on; the owner reads. Linters and formatters: `PROFILE.md` §3. Sources a stranger controls: the address after `#` and messages from another window. Sinks: `location.hash`, `innerHTML` in the slide list and the code editors. `page.js` looks an address up in the list of stops and takes messages only from its own frame. |
