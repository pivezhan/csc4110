# Stage 9: P-LOG, close the run and open the next

P-LOG is the only block that may rewrite the CURRENT RUN block. A run that has not been through P-LOG is
not closed, whatever its evidence says. Order matters; do the steps as numbered.

## Steps

| # | Step | Evidence |
|---|---|---|
| L-01 | **Cross-check the traceability matrix.** For every `R-nn` in the increment, every one of the eight cells holds an evidence id or `gap: <reason>`. Open each cited evidence line and confirm its `commit` is on `main` (or on the release tag) and its verdict is `pass`, `n/a` or `gate`. A `fail` in a cited cell blocks closing. | the row count checked; the ids of any cell rewritten |
| L-02 | **Refuse or proceed.** If any in-scope cell is empty and unexplained, do not close: write the missing work as the first item of the next CURRENT RUN and stop here with the run marked `open (L-02)`. | the verdict |
| L-03 | **Tick the tasks** in `plan.md` THE TASKS whose requirements closed; a task partly done stays unticked with a sub-item for the rest. | the task ids |
| L-04 | **Append the X-LOG entry** to `plan.md` and to `STATE.md`: date, run, increment, what closed (with the release tag and the deployment), what stayed open and why (gates, gaps), the next increment. | the X-id |
| L-05 | **Choose the next increment**, in this priority: (1) production is broken or a rollback happened in this run: the fix; (2) `main` is red: the fix or the revert (Lecture 19, slide 3: a red build is mended first); (3) a stage-8 finding whose severity the owner set as blocking; (4) a `gap` from L-01 the owner wants closed; (5) the first open task in THE TASKS not behind a gate, in the file's order. Write the reason beside the choice. | the task id and the rule that chose it |
| L-06 | **Rewrite the CURRENT RUN block** in `prompt.md` and its mirror in `STATE.md` with the template below. Move the closed run into "Previous runs". | the block |
| L-07 | **Write the four keys row** if stage 8 did not (deployment frequency, lead time, change failure rate, time to restore, for this run). | the row |
| L-08 | **Re-tailor check.** If this run changed `plan.md` beyond ticks and X-LOG (new tasks, new rules, new gates) or `prompt.md` beyond CURRENT RUN, mark `PROFILE.md` stale so the next run starts with P-TAILOR. | the hashes compared |
| L-09 | **Stage the changes** (`git add` of the touched paths). Commit only if `plan.md` RULES THAT BIND grants it; otherwise leave staged and say so. Never stage secrets, data exports or anything `PROFILE.md` §7 marks as sensitive. | `git status --short` |
| L-10 | **Idle rule.** If THE TASKS has no open item outside a gate and stage 8 raised nothing, write `Run n+1: idle; resumes on a new task, an answered gate or a monitor finding` as the CURRENT RUN and stop. The loop is not finished; it is waiting. | the block |

## The CURRENT RUN template (L-06)

```
| Field | Value |
|---|---|
| Run | <n+1>, opened <date>, on commit <sha> |
| Increment | <task id(s)> (<R-ids>) chosen by rule L-05(<k>) |
| Entry state | main <green/red, run url>; production <version>; staging <version>; open gates <G-...> |
| Items for this run | <stage: item> for anything beyond the standard checks (a re-run after a fail, a migration, a rotation due) |
| Human gates to put before the owner at the start of the run | <G-... : the question> |
| Stop when | <the increment's rows complete in STATE.md> or every gap written; then P-LOG |
```

## What P-LOG never does

- Close a gate.
- Mark a requirement done on the strength of a test it did not run.
- Delete evidence lines; a superseded line is kept and the new one cites it.
- Rewrite history: X-LOG entries are appended, never edited after the run closes.

## Exit

The next CURRENT RUN block exists in `prompt.md` and `STATE.md`; the X-LOG has this run's entry; the staged
paths are listed. The next run begins at P-PLAN (or P-TAILOR if L-08 marked the profile stale).

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-9-1 | The assistant may commit. X-LOG in `plan.md` and `devops/STATE.md`. When the loop idles, tell the owner which gates wait. |
