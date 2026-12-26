# CI and CD: rules a stage can cite

Load the section that a check names. A number in brackets is a slide of
[Lecture 19](../../docs/lectures/Lecture_19_Continuous-Integration_interactive.html) in §1 to §3 and of
[Lecture 20](../../docs/lectures/Lecture_20_DevOps_interactive.html) in §4. Lab 6 is the course's lab on GitHub
Actions. A row marked **(added)** is common practice that no lecture shows.

## 1. What continuous integration is, and what it is not

| Question | Answer |
|---|---|
| What is it? | everybody's work goes into one shared line of code at least once a day, and a machine builds and tests each arrival; a mistake is found while it is one change old [1, 2] |
| What does it ask of a team? | small pieces, handed in the day they are made; tests that a machine can run; a version that starts at any time [2] |
| What does not count? | one build at night; branches that stay apart for weeks; a fixed day for merging; a program that only builds on somebody's laptop [2, 3] |
| Why do it? | a mistake is cheapest on the day it is made; there is no big join to fear at the end; style checks and analysis get a place to run; one light tells everybody how the project stands |
| How else can parts meet? | all at once at the end, and then the search for the guilty part starts; or piece by piece onto a skeleton that already runs, with a test after each piece [2] |
| Must the product be finished? | no: what is there works from one end to the other, what is missing is simply not there yet |
| What does green mean? | that the stages somebody wrote have passed; a few tests make a green light that says little [4] |

## 2. The loop and its habits [3]

A push starts a run. The server fetches the code, builds it, tests it and tells the team red or green. For that it
needs one repository, a push that triggers it, a build and tests that run without hands, and small changes.

| Habit | What to check |
|---|---|
| Nobody has to help the build | a computer that has never seen the project clones it and makes the product with one command, twice with the same result |
| A build tool builds, the server only calls it | the project's own command (npm, Gradle, Maven, Make, a script) stands in the workflow |
| No editor needed | no step asks for an IDE or for a mouse |
| Small and often | one change, one commit, pushed the same day |
| At home first | build and tests have run on the author's machine before the push; the server is the second opinion |
| Red comes first | nobody builds on a red version; whoever turned it red repairs it or takes the change back, within minutes |
| Quick | about ten minutes from the push to the verdict; people do not wait longer |
| The likely mistake up front | cheap checks, and those that fail often, run first |
| Every platform the product runs on **(added)** | one job for each |
| The result is kept **(added)** | what a run has built is stored under the version it was built from |
| A witness without an interest | a change counts as done when the server says so |

## 3. The pipeline and the workflow file [4], Lab 6

| Topic | Rule |
|---|---|
| The pipeline is a file like any other | its stages stand in order; the first that fails ends the run, and one message goes out |
| A stage says yes or no | a failure that is swallowed and shown as green is the worst thing a server can do |
| A red check is mended in the code | not in the pipeline, and not by taking the test out (Lab 6 §4) |
| A workflow without real tests | is worse than none, because people believe its green light |
| The parts of a workflow | a YAML file in `.github/workflows`; what starts it (a push, a pull request, a time of day); jobs, each on a fresh machine; steps, each a command or a ready-made action such as `actions/checkout` |
| The course's workflow (Lab 6 §2) | `name: CI`; `on: push: branches: [main]` and `pull_request:`; job `test` on `ubuntu-latest`; `defaults.run.working-directory` is the one line to change; `actions/checkout@v5`; `actions/setup-node@v5` (`node-version: 20`), `actions/setup-java@v5` or `actions/setup-python@v6`; a step `Install` (`npm ci`, `pip install -r requirements.txt`); a step named **Unit tests** (`npm test`, `./gradlew test`, `pytest -v`) |
| The check on the pull request | is called `CI / test`; the log of **Unit tests** names every test and the total (Lab 6 §3) |
| Branch protection | lets `main` refuse a merge until the check is green; `CONTRIBUTING.md` asks for it where the rights allow |
| Secrets | live in the provider's encrypted store, never in the file (Lab 6 §1) |
| The runner is an empty machine | whatever the build needs, a step installs |
| A workflow that a model wrote | is read step by step: six models came to 69% similarity and 3% exact matches, with steps missing or renamed [5] |
| Pull requests of an agent | wait for a person before any workflow runs on GitHub; about 93% of them pass, fewer where agents commit more [5] |
| A security scan | is a stage of its own; without it a green light says nothing about security [5] |
| **(added)** | a build matrix, a cache for dependencies and a badge in the README are GitHub's ways to every platform, to speed and to one light for everybody |

## 4. The DevOps loop (Lecture 20)

| Topic | Rule [slide] |
|---|---|
| Two goals that clash | one side is paid for what is new, the other for what stays up; with a wall between them, releases are rare, large and feared [2] |
| One team | who writes it also runs it (Vogels, 2006). First the habits of the people change, then the way they work, then the tools; a new tool alone moves nothing [2] |
| Eight phases | plan, code, build, test, release, deploy, operate, monitor; what monitoring shows goes into the next plan, so the loop never ends [3] |
| Two halves | CI covers the first four phases, CD the last four [3] |
| Git alone | keeps versions; until something runs after a push there is no CI [3] |
| Continuous delivery | every version that passed could go out, and a person says when [3] |
| Continuous deployment | every version that passed goes out by itself [3] |
| Staging **(added)** | a twin of the real system for the last rehearsal; a look at security comes next, then the real one |
| Infrastructure as code | the servers are described in files, Terraform makes them and Ansible sets them up; the files are reviewed like code and make the same servers again on any day [3] |
| Microservices | a choice and no duty; a small project is simpler as one program [3] |
| Watching | not only whether it runs, also whether it became slower [3, 4] |
| Rollback | puts the last good version back; it is quick because that version exists already and nobody has to write a repair in a hurry [4] |
| Small releases | are easier to read, to test and to take back [4] |
| Four numbers | how often a release goes out, how long a change waits for it, how many releases fail, how long the repair takes (the four keys of DORA); measured, never felt [5] |
| **(added)** | rolling, blue/green and canary deployments and feature flags keep the damage of a bad release smaller still |

## 5. What has been measured about assistants and the loop [19/5, 20/5]

| Finding | Source |
|---|---|
| Nearly 5,000 people asked, 90% use AI at work; more gets done, and it breaks more often; AI makes strong teams stronger and weak ones weaker | DORA, 2025: https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report |
| 10,000 developers: 98% more pull requests, 91% more time in review, 9% more bugs per developer; the queue forms at the review | Faros AI, 2025: https://www.faros.ai/blog/ai-software-engineering |
| 67% spend more time on debugging code from an assistant (500 asked); 41% are sure that their checks would stop a bad change of an assistant (900 asked) | Harness, Jan and Aug 2025: https://www.harness.io/press-and-news/harness-releases-its-state-of-software-delivery-report ; https://www.harness.io/the-state-of-ai-in-software-engineering |
| 16 developers, 246 issues: they expected to be 24% faster, felt 20% faster and were 19% slower | METR, 2025: https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ |
| GitHub's agent opens a draft pull request, and a person has to approve before workflows run; 40 million jobs of Actions a day | Dohmke, 2025: https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/ |
| Six models write workflow files: up to 69% similar to the real one, 3% the same | Ghaleb & Rathnayake, arXiv'25: https://arxiv.org/abs/2507.17165 |
| 61,837 runs on pull requests of agents in 2,355 repositories: about 93% green, fewer where agents contribute more | Shah et al., arXiv'26: https://arxiv.org/abs/2604.18334 |
