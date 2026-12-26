# The evidence record

One line per check, appended to the evidence table in `STATE.md`. Nothing in the loop passes without one.

## The line

| Field | Rule |
|---|---|
| `id` | `E-<stage>-<n>`: stage 1 to 8, `n` counting up within the run (`E-4-012`). Never reused. |
| `check` | the check's id from the stage file (`T-07`, `C-03`) |
| `requirement` | the requirement ids the check serves (`R-12, R-14`), or `all`, or `-` |
| `how` | the exact command, or the file path and line range, or the URL of the run, PR or page |
| `result` | a number, a hash, or one quoted line of output. Not an adjective. `84 passed in 3.2s`, `branch 91%`, `sha256 3f9e...`, `run 1887 green`, `0 findings` |
| `commit` | the commit the check was run on (`git rev-parse --short HEAD`) |
| `date` | ISO date |
| `verdict` | `pass`, `fail`, `n/a (reason)`, `gate (G-...)` |

## Example

```
| E-4-003 | T-04 | R-07, R-08 | pytest tests/unit -q --cov=app --cov-branch | 61 passed; branch 88% (app/pricing.py 100%) | 7c1e2ab | 2026-12-04 | pass |
| E-2-011 | C-09 | R-07 | grep -rn "if kind ==\|elif kind ==" app/ | 0 lines | 7c1e2ab | 2026-12-04 | pass |
| E-6-002 | D-05 | all | https://github.com/org/repo/actions/runs/1887 | staging deploy green; smoke 5/5 | 7c1e2ab | 2026-12-04 | pass |
| E-5-001 | RL-04 | all | git tag -l v1.4.0 | v1.4.0 at 7c1e2ab; CHANGELOG entry 2026-12-04 | 7c1e2ab | 2026-12-04 | gate (G-RELEASE) |
```

## What is not evidence

- A sentence from the assistant that wrote the code saying the code is correct.
- A test the run wrote and did not execute.
- A screenshot without the command that produced it.
- A green badge whose run does not contain the test step and its total (Lab 6, the Unit tests step).
- A coverage figure without the criterion (line or branch) and the file it is measured on (Lecture 12).

## What to do with a `fail`

Record it as a fail, then open a row in the X-LOG, a debugging task (stage 2, table D) and, when the fault
is in the code, a regression test (stage 4, check T-13) before the fix. The evidence line of the fix cites
the fail's id.
