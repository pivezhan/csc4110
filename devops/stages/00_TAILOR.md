# Stage 0: P-TAILOR, fit the loop to this project

Run once when the loop is installed, and again whenever `plan.md` or `prompt.md` changes (the hashes at the
head of `PROFILE.md` no longer match) or a stage reports a missing binding. This is the only stage that reads
`plan.md` and `prompt.md` whole. Its output is `PROFILE.md` and one "Project notes" block at the foot of each
stage file. The generic body of a stage file is never edited, so a newer copy of `devops/` can replace it
without losing the project's notes.

The rule that governs tailoring is the first drawback of assistant-written code the course states
(Lecture 07, slide 35, "the name is the prompt"; GitHub Spec Kit and the Thoughtworks Radar on spec-driven
development): what the human did not write down, the assistant must not invent. Anything P-TAILOR has to
infer is written as a question under G-SCOPE, not as a fact.

## Entry

`plan.md` and `prompt.md` exist in the project root (or the owner names their paths). If neither exists,
copy `templates/plan.md` and `templates/prompt.md` there, fill TARGET and THE TASKS from what the owner
said, and put G-SCOPE first.

## Checks

| id | Check | Do | Evidence | Pass rule |
|---|---|---|---|---|
| Z-01 | The governing files are read whole | read `plan.md`, `prompt.md`, `README.md`, `CONTRIBUTING.md`, any `docs/` index | the paths and their sha256 (first 12) | all four located or their absence recorded |
| Z-02 | Project kind and stack detected from files, not from names | table 1 below: each manifest found → the binding it implies | the manifests found, one line each | every language with source files has a package manager binding |
| Z-03 | Requirements located and numbered | find where requirements or user stories live (`plan.md` THE REQUIREMENTS, README, `docs/`, issues); give each a stable `R-nn`; mark each testable or not (Lecture 02: a requirement a test can fail) | the list `R-nn → location → testable?` | every `R-nn` points to a sentence that exists; untestable ones listed under G-SCOPE |
| Z-04 | Non-functional requirements have numbers | for each quality attribute the TARGET names (speed, availability, size, accessibility), the number and how it is measured | the table in `PROFILE.md` §1 TARGET numbers | each has a number or a G-SCOPE question |
| Z-05 | Design located | UML sources (`*.puml`, `*.drawio`, `*.mmd`, images in `docs/uml/`), architecture notes; the style claimed (Lecture 06) | paths; the style named or "none stated" | `PROFILE.md` §6 filled, or "no design on file" and a stage-1 task opened |
| Z-06 | Pattern claims inventoried | grep docs and class names for pattern names (table 3); for each claim, the roles the docs name | `PROFILE.md` §6 rows | every claim has roles and a diagram, or is marked "claim without roles" for stage 2 |
| Z-07 | Tool bindings chosen | prefer what the repository already runs (config files, CI steps, Makefile targets); otherwise the defaults of table 2 for the stack; a **dev** tool may be added, a **runtime** dependency is G-ARCH | `PROFILE.md` §3 every row filled or reasoned | no row empty without a reason |
| Z-08 | CI located | the workflow files, their triggers, the required checks on `main`, the last run's status | path, run url, status | present, or stage 3 task "create the workflow" opened |
| Z-09 | Environments located | staging and production (URL, host, package index, store, device); how a deploy happens today; how a rollback happens today | `PROFILE.md` §3 rows | known, or G-PROD question "where does production live?" |
| Z-10 | Risk profile answered | §7 from the code (auth libraries, database, external API clients, file uploads, PII fields) | the rows, each with the file that shows it | every row answered from a file or marked "unknown, ask" |
| Z-11 | Checks that do not apply listed with reasons | table 4 by project kind, then the project's own | `PROFILE.md` §5 | every `n/a` has a reason from the project's nature |
| Z-12 | The increment defined | the unit of one run and the definition of done, from `plan.md`, `CONTRIBUTING.md` or the owner | `PROFILE.md` §4 | defined; if the owner has none, propose "one task, merged to `main`, green CI, deployed to staging" and gate it |
| Z-13 | Project notes appended | one block at the foot of each stage file (format below) naming the bindings, the n/a checks and any project rule for that stage | `PROFILE.md` §8 | every stage file ends with a notes block, even if it says "nothing project-specific" |
| Z-14 | The profile is stamped | the date and the two hashes at the head of `PROFILE.md`; X-LOG entry | the stamp line | present |

## Table 1: what a file implies

| Found | Implies |
|---|---|
| `pyproject.toml`, `setup.py`, `requirements*.txt`, `poetry.lock`, `uv.lock`, `Pipfile.lock` | Python; package manager from the lockfile |
| `package.json`, `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `tsconfig.json` | JavaScript / TypeScript |
| `pom.xml`, `build.gradle(.kts)` | Java / Kotlin; JUnit 5 |
| `go.mod` | Go |
| `Cargo.toml` | Rust |
| `*.csproj`, `*.sln` | .NET |
| `Gemfile.lock` | Ruby |
| `CMakeLists.txt`, `Makefile` with `.c/.cpp` | C / C++ |
| `Dockerfile`, `compose.yaml`, `docker-compose.yml` | container build and local run |
| `.github/workflows/*.yml`, `.gitlab-ci.yml`, `Jenkinsfile`, `azure-pipelines.yml` | CI provider |
| `terraform/`, `*.tf`, `pulumi`, `serverless.yml`, `fly.toml`, `render.yaml`, `vercel.json`, `netlify.toml`, `Procfile`, `app.yaml` | deploy target and infrastructure as code |
| `migrations/`, `alembic/`, `prisma/`, `db/migrate` | database migrations (stage 6) |
| `tests/`, `test/`, `__tests__/`, `spec/`, `src/test/java` | test tree and its runner |
| `.pre-commit-config.yaml`, `.husky/`, `lefthook.yml` | local hooks: lint, format, secret scan |
| `CHANGELOG.md`, `*.md` under `docs/`, `installation.md` | release notes, docs, the install path stage 3 follows |

## Table 2: default bindings by stack (used only where the repository has none)

| Stack | Unit tests | Coverage | Lint / format | Types | Complexity and smells | Security (SAST) | Dependency audit | Secrets | Property / fuzz | Profiler, memory |
|---|---|---|---|---|---|---|---|---|---|---|
| Python | `pytest -q` | `pytest --cov=<pkg> --cov-branch --cov-report=term-missing` | `ruff check .`, `ruff format --check .` (or pylint, flake8, black) | `mypy <pkg>` | `radon cc -s -n C <pkg>`, `radon mi <pkg>`, `pylint --disable=all --enable=R` | `bandit -r <pkg>`, `semgrep --config auto` | `pip-audit` | `gitleaks detect` | `hypothesis`; `atheris` | `python -m cProfile`; `tracemalloc`; `memray` |
| JavaScript / TypeScript | `npm test` (jest, vitest) | `vitest run --coverage` / `jest --coverage` (branch on) | `eslint .`, `prettier --check .` | `tsc --noEmit` | `eslint` with `complexity`, `max-lines-per-function`, `max-params`, `max-depth` | `semgrep --config auto`, `eslint-plugin-security` | `npm audit --audit-level=high` | `gitleaks detect` | `fast-check` | Chrome DevTools / `node --cpu-prof`, `--heap-prof` |
| Java / Kotlin | `mvn test` / `gradle test` (JUnit 5) | JaCoCo (branch) | Checkstyle, Spotless | compiler | PMD, SpotBugs | SpotBugs + FindSecBugs, semgrep | OWASP Dependency-Check, `mvn versions` | `gitleaks detect` | jqwik, Jazzer | JFR, VisualVM |
| Go | `go test ./...` | `go test -coverprofile` (statement) | `gofmt -l .`, `golangci-lint run` | compiler, `go vet` | `gocyclo`, `golangci-lint` | `gosec` | `govulncheck ./...` | `gitleaks detect` | `testing/quick`, `go test -fuzz` | `pprof`, `-race` |
| Rust | `cargo test` | `cargo llvm-cov` / `tarpaulin` | `cargo fmt --check`, `cargo clippy -D warnings` | compiler | `clippy` cognitive complexity | `cargo audit`, `cargo deny` | `cargo audit` | `gitleaks detect` | `proptest`, `cargo fuzz` | `perf`, `valgrind` |
| C / C++ | ctest, GoogleTest, Catch2 | `gcov`/`lcov` (branch) | `clang-format --dry-run` | `clang-tidy` | `lizard`, `cppcheck` | `cppcheck`, `clang --analyze`, CodeQL | distro / vcpkg advisories | `gitleaks detect` | libFuzzer, AFL++ | `-fsanitize=address,undefined`, `valgrind`, `perf` |

## Table 3: pattern names to grep for (claims, not proof; stage 2 proves)

`Factory`, `AbstractFactory`, `Builder`, `Prototype`, `Singleton`, `Adapter`, `Bridge`, `Composite`,
`Decorator`, `Facade`, `Flyweight`, `Proxy`, `ChainOfResponsibility`/`Handler`, `Command`, `Interpreter`,
`Iterator`, `Mediator`, `Memento`, `Observer`/`Listener`/`Subscriber`, `State`, `Strategy`,
`TemplateMethod`, `Visitor`, `Repository`, `Middleware`, `MVC`/`Controller`/`View`/`Model`, `Service`,
`DependencyInjection`/`Container`.

## Table 4: checks that are n/a by project kind (write the reason into `PROFILE.md` §5)

| Kind | Not applicable | Replace with |
|---|---|---|
| Library / package | stage 6 server deployment, stage 8 uptime | publish to the index as the deploy; download and import smoke test as monitor |
| CLI | web security checks (XSS, CSRF), uptime | input parsing fuzz; crash and exit-code checks; version flag |
| Notebook / research code | staging and production, rollback | a clean-kernel run from top as the build; a results-reproducibility test as the acceptance test |
| Mobile | server rollback | store release track as staging; phased rollout as canary |
| Data pipeline | UI tests | data contract tests; idempotent re-run as rollback |
| Course / student project | production traffic monitoring | the demo and the grader as the user; the CI run and the deployment URL as the evidence |

## The project notes block (appended to the foot of every stage file)

```
## Project notes (P-TAILOR, <date>)

| id | Note |
|---|---|
| N-<stage>-1 | <binding, rule or n/a that this stage must know, one line, with the PROFILE.md row or plan.md rule it comes from> |
```

## Exit

`PROFILE.md` complete and stamped; every stage file carries a notes block; the open G-SCOPE / G-ARCH / G-PROD
questions listed in `prompt.md` CURRENT RUN; X-LOG entry written. Then P-PLAN.

## On failure

A binding that cannot be found is a question in CURRENT RUN, never a default silently chosen. A requirement
that cannot be made testable goes to G-SCOPE with the sentence as written and the sentence proposed.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-0-1 | The manifests found: `requirements-dev.txt`, `pyproject.toml` (ruff), `.prettierrc.json`, `devops/ci.yml` (it waits for G-CI). Kind: static web page and course project; table 4 replaces traffic monitoring by the workflow run and the address. |
