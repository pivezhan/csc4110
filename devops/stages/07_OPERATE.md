# Stage 7: P-OPERATE, the version that is live, and the people who answer for it

Between the deploy and the next plan the product has to run. "You build it, you run it" (Vogels, 2006, in
Lecture 20, slide 2) means that one team writes the code, ships it and answers for it at night. This stage
keeps up to date what the team needs for that: the runbook, the secrets, the backups, the way through an
incident, and the means to survive a fault that no test has caught.

**The drawbacks this stage answers.** 67% of developers spend more time debugging code that AI wrote, and only
41% are fully confident that their deployment checks would stop a bad change (Harness, 2025; Lecture 20,
slide 5). The runbook therefore expects that somebody will have to go back a version, and says how. Holes in
third-party software often become known only after it has shipped (Log4Shell, 2021) **(added)**.

Lectures: 20 DevOps, 18 Security, 09 Testing (fault tolerance), 02 Requirements (privacy). What no public
slide of the course shows is marked **(added)**.

## Entry

Stage 6 exit met; `PROFILE.md` §3 binds the secrets store, the backup, the logs; §7 holds the risk profile.

## Checks

| id | Check | Rule | Pass |
|---|---|---|---|
| OP-01 | The runbook is current | L20 slide 2: the team that wrote it also runs it, so it writes down how **(added)**: start, stop and restart, read the logs, restore a backup, change a secret, go back to the previous tag, and whom to call | `RUNBOOK.md` (or the section the profile names) read against this release: every command in it run or rehearsed in this cycle, with the date |
| OP-02 | Fault tolerance named | L09 slide 2: two answers to any fault: keep it from being written (reviews, inspections), or survive it (rollback, redundancy, mirroring) | for each component: what happens when it fails (restart, failover, degrade, roll back), written and tried once |
| OP-03 | Backups taken, one restore proven | L09 slide 2: mirroring and redundancy belong to tolerance; a backup counts only after somebody has restored it **(added)** | the backup schedule and location; a restore performed onto staging in this cycle with the row count or file hash compared |
| OP-04 | Secrets out of the repository, rotated, least privilege | L01 slide 49: a token in the history is a token that has leaked; a store of its own holds the secrets, each account may do only what it needs, and secrets are changed from time to time **(added)** | the secret scanner on the whole repository and its history (`gitleaks detect`); each secret's store and last rotation date in the project notes; service accounts with the minimum rights (G-SECRET for any change) |
| OP-05 | Auditing: who did what, when | L18 slide 3: the audit log keeps who did it, what and when, so that nobody can deny it later; a log that the program itself can change proves nothing **(added)** | administrative and data-changing actions logged with actor and time; the log written to a place the application process cannot edit |
| OP-06 | No secret and no personal data in the logs | L15 slide 6: follow a secret forward through the program, and no log and no connection may lie on its way; L02 slide 12: privacy also asks which data one never keeps | a grep of the log format and a forward slice from each secret and each personal field; `0 sinks` |
| OP-07 | Third-party software watched after release | **(added)** new holes in old libraries become known every week, so the scan of stage 3 (B-04) runs on a schedule as well | the dependency audit scheduled (weekly, or on every advisory); the last run's date and findings |
| OP-08 | The incident path written | L20 slide 2: one team, no hand-offs, also at 3 a.m.; slide 4: first go back to the good version; then the diagnosis (stage 2, table D); L16 slide 3: a test proves the fix | who is paged, how, the first action (roll back, DP-05), the second (D-01 to D-06), the third (stage 8 M-08 review); tried once as a drill |
| OP-09 | Data handled as the risk profile and the gates say | L02 slide 12: which data the product asks for, and which it never keeps; G-DATA: deleting, migrating, exporting | retention periods and deletion paths written; any export or deletion in this cycle has the owner's word |
| OP-10 | The live version known | L20 slide 4: the dashboard names the version that is live, and the one before it stays ready | production's version string equals the tag; the previous tag and artifact still retrievable |

## Gates

G-SECRET: any new credential or rotation. G-DATA: retention, deletion, export, restore onto a shared
environment.

## Exit

Runbook, backups, secrets, audit and incident path verified for this release; traceability column 7 holds
the runbook entry per `R` that changed an operation. Then P-MONITOR.

## On failure

A missing restore proof blocks nothing today and is the first item of the next run (L-05 rule 3). A secret
found in history is rotated first (G-SECRET), then removed from history only on the owner's word: rewriting
what others have already pulled is otherwise forbidden (L01 slide 47).

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-7-1 | The runbook is in `plan.md`. No secret, no log, no account. On call: the owner. |
