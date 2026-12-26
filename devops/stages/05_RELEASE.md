# Stage 5: P-RELEASE, the increment merged, stamped and gated

The first phase of the operations half (Lecture 20, slide 3): the change reaches `main`, gets a version, is
built once into an artifact, and passes the security check that stands before production. Nothing is rebuilt
after this stage; stage 6 deploys what this stage hashed.

**The drawbacks this stage answers** (Lecture 20, slide 5). With assistants, pull requests went up by 98%,
review time by 91% and bugs per developer by 9% (Faros AI, 2025): the extra work waits at the review, between
Code and Build. Only 41% of the teams are fully confident that their deployment checks would stop a bad
change (Harness, 2025). And "green means your stages passed" (Lecture 19, slide 5): a security scan that is
not one of the stages is not covered by the green check.

Lectures: 19 Continuous Integration, 20 DevOps, 18 Security, 01 Version Control (tags), 09 Testing
(regression). Reference: `references/ci_cd_checks.md` §4 when a check names it. What no public slide of the
course shows is marked **(added)**.

## Entry

Stage 4 exit met; the pull request approved by a non-author (stage 2 C-20) with the check green on its last
commit; `PROFILE.md` §3 binds the versioning scheme, the artifact and the registry.

## Checks

| id | Check | Rule | Pass |
|---|---|---|---|
| RL-01 | Merge only green, only reviewed, only through the pull request | CONTRIBUTING: no direct commits to `main`; L01 slide 51: nobody forces a push on a branch that others use; Lab 6 §4: a red check is never merged | the merge commit on `main`; the approving review; the green check on the merged head |
| RL-02 | `main` green after the merge | L19 slides 2, 3: every merge is built and tested, and a red build is mended first, before anything else; L01 slide 47: on a shared branch `git revert` undoes a commit and keeps the history, `reset` would rewrite it | the push-to-main run url, green; if red, the revert or fix commit cited and no further merge until green |
| RL-03 | Full regression before the release | L09 slide 9: the same tests, run again for a new reason; all of them before a release **(added)** | the full suite's total on `main` (not only the smoke set) |
| RL-04 | The version stamped | L01 slide 31: a tag is a name that does not move; `git tag -a vX.Y.Z -m` makes it, and `git push origin vX.Y.Z` sends it, because tags travel separately; L20 slide 3: Release is the first phase of operations | the tag name per the scheme in `PROFILE.md`; the tag on the merge commit; pushed |
| RL-05 | The artifact built once from the tag, hashed, stored | **(added)** what was tested is what goes live: stage 6 takes this artifact to staging and then to production | artifact name, version, sha256, registry url (image digest, wheel hash, bundle hash) |
| RL-06 | The changelog and the release notes | the course's own run-book idiom (`CHANGELOG.md`, newest first, dated); the notes list the `R` ids closed, the fixes with their proof tests, the known limitations; written for the user, not the developer | the entry in `CHANGELOG.md`; the notes before the owner (G-RELEASE) |
| RL-07 | Nothing in the release that no task asked for | L02 slide 21: extras that nobody asked for cost money and add bugs; slide 27: a change without a requirement behind it stands out; L04 slide 10: simplicity, the work not done | `git log <previous tag>..<tag>` read: every commit maps to a task id; an unmapped one is reverted or gets a task and the owner's word |
| RL-08 | The security check before production | **(added)** three scans on the tag: the libraries, the code, the secrets; L14 slide 2: a finding blocks; L18 slides 4, 5: review with tools, then try to break in yourself | on the tag: the dependency audit, the SAST scan and the secret scan, each `0 findings` or triaged with the owner; T-24 (the three attacker tests) run once by a human or a separate session |
| RL-09 | Delivery or deployment, as the profile says | L20 slide 3: with continuous delivery the product is ready and a human presses; with continuous deployment it is live as soon as the tests pass | the mode named in `PROFILE.md`; under delivery, G-PROD is the button; under deployment, RL-08's gates are automated stages in the pipeline and `plan.md` RULES THAT BIND grants it |
| RL-10 | The release is reversible | L20 slide 4: going back is one more deploy, of a version that is known to be good, so that version stays available with its hash; and it must be able to read the data that the new one has written **(added)** | the previous tag and artifact named in the release record; migration notes say what the previous version does with the new data |
| RL-11 | Branch protection matches the rules | CONTRIBUTING: branch protection on `main` when permissions allow; the checks that a merge needs are the stages of the pipeline **(added)** | the required checks list on `main` equals the pipeline's gate stages (lint, unit, integration, audit) |

## Gates

G-RELEASE: the version number and the release notes. G-PROD opens here if the profile says continuous
delivery.

## Exit

Tag, artifact hash, changelog entry and release record written; traceability column 5 holds the tag per `R`;
G-RELEASE answered or the run continues to staging only. Then P-DEPLOY.

## On failure

A red `main` is reverted before anything else; a failed security check blocks the tag until triaged; a
release note the owner rejects is rewritten, the tag is not moved (L01 slide 31; a new patch tag follows a
fix).

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-5-1 | Tags `vX.Y.Z` after G-RELEASE. The artifact is `docs/` at the tag; its hash is the tree id `git rev-parse vX.Y.Z:docs`. Changelog: `CHANGELOG.md`. |
