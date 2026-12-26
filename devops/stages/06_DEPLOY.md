# Stage 6: P-DEPLOY, staging, the rehearsal, then production through the gate

The release goes live in two moves. First to staging, a twin of the real system on which the last rehearsal
runs **(added)**; then, after the security check, to production, where the users are. The way back is
rehearsed before production is touched, because Lecture 20, slide 4, counts on it: a small change that goes
wrong is taken back with one more deploy of the version before it.

**The drawbacks this stage answers** (Lecture 20, slide 5). "More changes, less stable": 90% of nearly 5,000
respondents use AI at work, throughput went up and stability went down (DORA, 2025). Fewer than half trust
their deploy checks to catch a bad change that AI wrote (Harness, 2025). "Slide 3's loop survives it; slide
4's rollback makes it cheap."

Lectures: 20 DevOps, 19 Continuous Integration, 18 Security, 09 Testing (smoke). Reference:
`references/ci_cd_checks.md` §4 when a check names it. What no public slide of the course shows is marked
**(added)**.

## Entry

Stage 5's tag, artifact hash and security verdict; `PROFILE.md` §3 binds the environments, the deploy and
rollback commands, the migration tool; G-PROD's state is known.

## Checks

| id | Check | Rule | Pass |
|---|---|---|---|
| DP-01 | Staging first, the same artifact | **(added)** staging has the setup of production and no users; it gets the artifact that stage 5 hashed (RL-05), never a new build | the deploy run url; the artifact hash on staging equals RL-05's |
| DP-02 | The environment is code | L20 slide 3: infrastructure as code (Terraform, Ansible): the servers are described in files that are versioned and reviewed like the program, so the same environment can be made again at any time; its settings come from environment variables or the secrets store **(added)** | the IaC or container definition in git; the staging environment rebuilt from it at least once per release cycle; no hand-edited server |
| DP-03 | Smoke, then acceptance, on staging | L09 slide 9: the smoke test, a few tests that tell whether the rest is worth running; slide 7: acceptance belongs to the customer, their setting and their data; stage 1 §B-out holds these tests | the smoke set green on staging; every `A-nn` of the increment green on staging or signed by the owner |
| DP-04 | Migrations rehearsed, with the way back | L20 slide 4: the version before this one must be able to run again, so the changed data has to fit it as well **(added)**; the migration tool bound in `PROFILE.md` | the migration applied on a staging copy of production data (synthetic where G-DATA forbids a copy); the down path or the backward-compatible schema proven by running the previous version against the migrated data |
| DP-05 | Rollback rehearsed | L20 slide 4: when the alert fires, going back is just a deploy of a version that is known to be good, and nobody has to repair anything in a hurry; the fix follows later as the next version | the rollback command run once on staging for this release; the time it took recorded (stage 8's time to restore baseline) |
| DP-06 | The security check between staging and production | **(added)** stage 5 RL-08 attached; L18 slide 3: the address opened while logged out and the changed number, tried on staging | RL-08's verdicts cited; T-24 green against staging |
| DP-07 | Production only through G-PROD | L20 slide 3: under continuous delivery a human presses; continuous deployment only when `plan.md` grants it and every gate is automated; LOOP.md §7 | the owner's answer in the run record, or the pipeline rule that stands in for it, cited |
| DP-08 | One increment per deployment | L20 slide 4: a small change can only do small damage, and one knows at once which change it was; L19 slide 2: small doses | the production deploy carries one tag, one increment; batching two increments needs the owner's word |
| DP-09 | The first minutes watched | L20 slide 4: watch the error rate from the minute of the deploy, with an alert that fires at a limit set before (there 5%); a slow answer is a signal, too; the graph shows it long before a user writes | the smoke set run against production; error rate and latency compared to the previous version for the first minutes; the result recorded; on a failed check, DP-05's rollback is run, not debugged in place |
| DP-10 | The deployment recorded | L20 slide 5: "Measure it; feelings lie."; the four keys of DORA are counted from this record **(added)** | version, environment, time, who pressed, run url, the commit's timestamp (for lead time) in `STATE.md` |

Beyond the course: rolling, blue/green and canary deployments and feature flags are standard ways to keep the
damage of a bad change even smaller. Lecture 20 teaches the rollback as the safeguard and names none of
these; a project that uses one records it in the project notes as an addition, with the rollback of DP-05
still rehearsed.

## Gates

G-PROD: the production deployment, and any rollback that loses data. G-DATA: a staging copy of production
data; a migration that deletes or exports.

## Exit

The release on staging with DP-03 green and DP-05 rehearsed; on production only through DP-07; traceability
column 6 holds the environment and run per `R`. Then P-OPERATE.

## On failure

A failed production check is rolled back first (DP-05) and diagnosed second (stage 2, table D). A failed
staging deploy never proceeds to production. A migration that cannot be reversed is G-DATA before it runs
anywhere but staging.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-6-1 | Staging: the owner's private preview, which also shows the draft teams. Production: the folder `csc4110` of the owner's site, a copy of `docs/` on `main`, after G-PROD. Mode: continuous delivery; merge, then copy (`plan.md`, THE RUNBOOK). Rollback: `git revert`, then copy. |
