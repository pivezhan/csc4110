# Stage 8: P-MONITOR, the signals, the four keys, and the tasks they produce

"Monitor feeds Plan" (Lecture 20, slide 3): what production shows becomes the next plan, so the loop never
ends. This stage turns errors, speed and the behavior of the users into numbers in `STATE.md` and into tasks
in `plan.md`. It is also where the loop measures itself: "Measure it; feelings lie." (slide 5).

**The drawbacks this stage answers** (Lecture 20, slide 5, with Lectures 16 and 19). Developers with an
assistant expected to be 24% faster, felt 20% faster and were measured 19% slower (METR, 2025): "Feelings are
hypotheses." DORA 2025 found more throughput and less stability, and "AI amplifies your loop." So this stage
writes down in every run how often the project deploys, how often a deploy fails and how long the repair
takes.

Lectures: 20 DevOps, 02 Requirements (the numbers), 06 Architecture (metrics), 09 Testing (the chain),
16 Debugging, 17 Code Review (defect density), 15 Dynamic Analysis (false alarms). What no public slide of the
course shows is marked **(added)**.

## Entry

Stage 7 exit met; `PROFILE.md` §3 binds logs, metrics, alerts, the issue tracker; stage 1's NFR numbers.

## Checks

| id | Check | Rule | Pass |
|---|---|---|---|
| M-01 | One signal per non-functional number | L02 slide 14: a non-functional requirement names a number and the conditions under which it holds; L20 slide 3: monitoring and logging show whether it does | for every NFR of `plan.md`: the metric, where it is read, the alert threshold, the current value; an NFR with no signal is a gap in traceability column 8 |
| M-02 | "Has it got slower?" | L20 slide 4: the dashboard shows more than up or down; error rate and speed of the new version stand next to those of the old one | latency and error rate of this version against the previous, over the first day; the comparison as two numbers |
| M-03 | Logs that can be read back | **(added)** every line has fields and the id of its request, so that one request can be followed through all parts; L18 slide 3: who did what and when; OP-06: no secrets, no personal data | one request traced end to end by its correlation id in the logs; the log format structured |
| M-04 | The four keys for this run | L20 slide 5 measures instead of asking how it felt; DORA's four keys **(added)**: deployment frequency, lead time for changes, change failure rate, time to restore | the row appended to `STATE.md`: deployments this run; lead time = production time − first commit time of the increment; change failure = did this deployment need a rollback or a hotfix; time to restore = DP-05's rehearsal or the real incident |
| M-05 | Defects counted, not people ranked | L17 slide 5: the numbers judge the process, never the people; L13 slide 8: defect density counts the defects before the release; the issue tracker holds each one | bugs found after release this run, by `R` and by stage that should have caught them; filed as issues with labels |
| M-06 | Code health over time | L06 slide 18: the coupling factor compares systems of any size, so also this release with the one before; L15 slide 9: the share of false alarms of each tool; the trend of the coverage **(added)** | three trend lines in the project notes: coupling (CF or CBO of the hub classes), branch coverage, tool false-alarm rate; a worsening trend opens a task |
| M-07 | Users validate, continuously | L02 slide 24: ask the people who asked, with every requirement and not only at the end; L04 slide 21: the feedback of the sprint review reshapes the backlog; L03 slides 21, 22: every delivery shows what the users think of it | the feedback of this cycle (owner, users, graders, support) listed; each item becomes a requirement change (G-SCOPE), a bug, or "noted, not acted on", with the reason |
| M-08 | Every production failure walked back to its fault | L09 slide 3: mistake → fault → failure → error; a patch on the failure hides a symptom, so walk back as far as you can; L16 slides 2, 3: from the failure upstream, and a test that failed first proves the fix | for each incident: the fault's file and line, the regression test id, the stage that should have caught it and the check added there |
| M-09 | The amplification check | L20 slide 5: AI makes a good loop better and a weak one worse; L19 slide 5: the pass rate falls where agents commit more | if this run's change failure rate or time to restore worsened against the previous row, the next CURRENT RUN shrinks the increment and adds review time (L-05 rule 3); written as a line, not a feeling |
| M-10 | Findings become tasks | L20 slide 3: monitor feeds plan | every M-02 to M-09 finding appears in `plan.md` THE TASKS with a requirement id or a bug id, or in THE HUMAN GATES |

## Gates

G-SCOPE: a finding that changes a requirement. G-DATA: user-behaviour data collected beyond what the privacy
requirement allows.

## Exit

The four keys row; the signals table per NFR; the findings as tasks; traceability column 8 filled per `R`.
Then P-LOG.

## On failure

A missing signal for an NFR is a gap, not a pass. An alert that fired during the run is an M-08 incident
with its walk-back, whether or not a rollback happened.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-8-1 | Signals: the workflow run on `main`, the address, the numbers of `plan.md` TARGET. Findings go to `plan.md` THE TASKS. |
