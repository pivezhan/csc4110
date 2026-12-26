# Stage 3: P-BUILD, a build that works from a fresh clone and runs by itself

Prove that a script can produce the product from the repository alone, on a machine that has nothing
installed, and that the same script runs in CI on every push and pull request. Lecture 19, slide 3, asks for
exactly this: a fresh clone, one command, and the same result every time.

**The drawbacks this stage answers** (Lecture 19, slide 5). The agent commits now and opens the pull
request, so the first step of the CI loop is the agent's (GitHub, 2025). Six models that were asked for a
GitHub Actions workflow reached 69% similarity and 3% exact matches, with steps missing or renamed (Ghaleb &
Rathnayake, arXiv'25), hence the rule "Read every step it writes." About 93% of the pull requests of agents
pass CI, fewer where agents commit more (Shah et al., arXiv'26). A workflow that runs and tests nothing also
turns green, and that is worse than having none, because people trust the color. "The machine verifies; you
choose what it verifies."

Lectures: 19 Continuous Integration and its exercise (Lab 6), 20 DevOps, 01 Version Control, 18 Security.
Reference: `references/ci_cd_checks.md` §1 to §3 when a check names it. What no public slide of the course
shows is marked **(added)**.

## Entry

Stage 2's pull request exists. `PROFILE.md` §3 binds the package manager, the install command, the build
command, the dependency audit and the CI provider.

## Checks

| id | Check | Rule | Pass |
|---|---|---|---|
| B-01 | Fresh clone, one command | L19 slide 3: nothing but the repository, and the same result every time; Lab 6 §1: one command builds and tests everything on your own machine, and that command is the build script | `git clone <url> <tmp>` into an empty directory, then the install and build commands of `PROFILE.md` exactly as `installation.md` / README state them; exit 0; the commands and their output totals in the evidence line |
| B-02 | The build is a script, not an IDE | L19 slide 3: an IDE is not needed, a build without hands is; the project's own tool runs it (npm, Gradle, Make, a Python script); Lab 6 §1: the test command really starts the tests, not the placeholder that `npm init` writes; `pytest` stands in `requirements.txt` | the manifest (`package.json`, `pyproject.toml`/`requirements.txt`, `build.gradle`, `Makefile`) carries the build and test commands; no step that needs a GUI |
| B-03 | Dependencies pinned, lockfile committed, nothing generated committed | Lab 6 §1: `package-lock.json` is part of the repository; L01 slide 49: sources go in, what a tool can make again stays out; whatever the build expects of the machine is written down **(added)** | the lockfile in git; `git ls-files` shows no build output; runtime versions stated (`.python-version`, `engines`, `.tool-versions` or the README) |
| B-04 | Third-party libraries scanned | **(added)** known holes also come in with the libraries (Log4Shell, 2021), so a tool compares every version with the public lists of them | the bound audit (`pip-audit`, `npm audit --audit-level=high`, `govulncheck`, `cargo audit`, OWASP Dependency-Check) run; `0` high or critical, or each one triaged with the upgrade or the reason |
| B-05 | The workflow exists, triggers on push to `main` and on every pull request | Lab 6 §2: `.github/workflows/ci.yml` with `on: push: branches: [main]` and `pull_request:`; L19 slide 3: a push starts the run, and the pull request shows its result to everyone | the file path; the two triggers; the last run url |
| B-06 | Every step of the workflow read | L19 slide 5: "Read every step it writes."; Lab 6 §2: one line, the working directory, has to be changed; nobody copies a workflow that they cannot explain | a line-by-line reading recorded: checkout, setup with the pinned runtime version, install from the lockfile (`npm ci`, `pip install -r requirements.txt`, `./gradlew`), a step named **Unit tests** that runs the real test command |
| B-07 | The runner is a clean machine | L19 slide 3: the runner knows nothing but the repository, so whatever the build needs is installed by a step | every tool the build needs is installed by a workflow step; nothing assumed from a laptop |
| B-08 | No secret in the workflow or the build | Lab 6 §1: no password and no key in a workflow file; L01 slide 49: a secret that was pushed once has leaked; the provider's encrypted store holds it **(added)** | the secret scanner on the workflow files; any secret referenced as `${{ secrets.NAME }}` or an environment variable, its value nowhere in git (G-SECRET names the store) |
| B-09 | The Unit tests step shows a total greater than zero and the whole suite | Lab 6 §3: open the log and read which tests ran and how many; L19 slide 5: "green means your stages passed", so a thin suite lets defects through under a green check | the step log's total, equal to the local total of B-01; every test directory included |
| B-10 | Fail fast, stop at the first failing stage, one verdict | L19 slides 3, 4: stop early, and everybody hears of it; the quick checks come first; the worst outcome is a failure that is shown as green | the job order: lint and type check, unit, integration, build artifact; no `continue-on-error` without a written reason |
| B-11 | Fast | L19 slide 3: done in about ten minutes | the last run's duration; over ten minutes opens a task (split jobs, cache, trim) |
| B-12 | One job for each platform | **(added)** one job for each platform and runtime that the product ships on; Lab 6 §2: a second job for a second folder (front end and back end) | one job per runtime the product ships on (a matrix is the tool's form of it) |
| B-13 | An artifact from every build, with a version identifier | **(added)** every build keeps its result under a version; stage 5 releases this artifact and never builds it again | the artifact's name, version (commit sha or tag) and hash uploaded by the workflow |
| B-14 | Green on the pull request before review ends | Lab 6 §5: a reviewer approves only when the check is green; L19 slide 3: build and test at home before the push | the PR's check green on its latest commit (stage 2 C-20 cites this line) |

## The reference workflow (Lab 6's Python template; Node and Gradle differ in the setup and run lines)

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: .        # CHANGE: the folder holding requirements.txt
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: "3.12"
      - name: Install
        run: pip install -r requirements.txt
      - name: Unit tests
        run: pytest -v
```

Node: `actions/setup-node@v5` with `node-version: 20`, `npm ci`, `npm test`. Gradle: `actions/setup-java@v5`,
`chmod +x gradlew`, `./gradlew test`. Add the lint, type, audit and artifact steps of B-04, B-10 and B-13 as
their own named steps before and after **Unit tests**; the name **Unit tests** is what stage 4 and the
course's reviewers look for.

## Gates

G-ARCH: a new runtime dependency found by B-03 that stage 1 did not approve. G-SECRET: a secret the build
needs.

## Exit

B-01 to B-14 pass or are `n/a` with reasons; the PR's check is green; traceability column 3 holds the run
url per `R`. Then P-TEST.

## On failure

A red check is mended on the same branch before any other work (L19 slide 3; Lab 6 §4), and it is mended in
the code. Deleting the test or editing the pipeline until it turns green changes the check and leaves the
fault where it was.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-3-1 | `python3 tools/build.py` on Python 3.9 or newer, nothing to install. The workflow builds on 3.12 and compares with the committed `docs/`; it waits in `devops/ci.yml` until G-CI is answered, so its steps are run by hand in a fresh clone. The artifact is `docs/`. |
