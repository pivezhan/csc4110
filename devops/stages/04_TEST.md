# Stage 4: P-TEST, every approach the course teaches, applied to this increment

The suite that stage 3 runs has to mean something. This stage decides what it checks: the levels, the inputs,
the shape of each test, the coverage criterion, the dynamic checks and the security tests, and it records
the verdicts as numbers.

**The drawbacks this stage answers.** Each one stands on the closing slide of its lecture.
"The assistant writes tests. You own the oracle." (09, slide 10): the expected value comes from the
specification and never from running the code; 64% of the errors in test suites written by models were
assertion errors (Alves et al., EASE'25). "The model is fastest at what you finished." (10, slide 10): it
guesses the edges, 39% of its assertions on modular code were wrong (Bhatia et al., LLM4Code'24), and it
stays on the happy path (28.8% of throw statements reached, Zhang et al., ICSE'25). "Write the assertion; let
it write the scaffolding." (11, slide 10): a median line coverage of 100%, although only 7% to 84% of the
suites would even run (Al-Ahmad et al., 2026); buggy code in the prompt gives the buggy assertion (Zhao et
al., 2026). "Let coverage steer the generator; keep the verdict yourself." (12, slide 10): coverage never
predicted found bugs above 0.5 (Zhao et al., ISSTA'26), and null, empty, negative and catch blocks stay dark
(Shi et al., arXiv'26). "You write the assertions, it writes the code." (13, slide 10): the instruction to do
TDD made regressions more frequent, a map of the tests at risk cut them to a third (Alonso et al., 2026); a
red test proves that it ran, and only a reader sees whether it failed for the right reason (Böckeler, 2026);
an agent kept trying to delete the failing test (Orosz & Beck, 2025). "You judge the crash" (15, slide 10):
70% of the crashes from generated fuzz drivers were false (Amusuo et al., arXiv'25). "Generated code is
reviewed code, or insecure" (18, slide 5): 91% of the audited vibe-coded apps had a vulnerability, most of
them in access control, injection and authentication (Deng et al., arXiv'26).

Lectures: 09 Testing, 10 Testing Inputs, 11 Unit Testing, 12 Coverage, 13 TDD, 15 Dynamic Analysis,
18 Security. References, by section only: `references/test_techniques.md`, `references/security_checks.md`.
What no public slide of the course shows is marked **(added)**.

## Entry

Stage 3 green; §B-out (acceptance tests `A-nn`) from stage 1; `PROFILE.md` §3 binds the runners, the
coverage tool and criterion, the dynamic tools; §7 holds the risk profile.

## A. What a test is, and the levels (Lecture 09, Lecture 11)

| id | Check | Rule | Pass |
|---|---|---|---|
| T-01 | Three steps, expected value written before the run | L09 slide 5: run it with one chosen input; compare the result with an answer that was written down before the run; report, silent on a match and loud on a difference; slide 10: write the answer first, because a value that the code itself printed only repeats the code | for every new or generated test, the expected value traces to a requirement, a partition or a boundary (T-05 to T-07), never to the code's own output |
| T-02 | The four levels, as the profile binds them | L09 slide 7: unit (the programmer, one function, white box); integration (the interfaces between parts, white box); system (a test group, the whole product, black box); acceptance (the customer, their setting and data, black box); beta and regression are not further levels | each `R` has a test at each bound level or an `n/a` with a reason; the `A-nn` acceptance tests exist as executable tests or a scripted walkthrough the owner signs |
| T-03 | Unit means isolated | L09 slide 8: one class of yours with everything else stubbed or mocked, so that a failure names the class; whatever touches a real database, a network or a second class of yours is integration; Lab 6 §1 draws the same line for the tests that CI runs as **Unit tests** | the unit directory contains no network, database or file-system access; such tests live under integration |
| T-04 | Black box and white box both | L09 slide 6: each one is blind where the other one sees: the specification says nothing about a hidden back door, and the code says nothing about a lock-out that nobody wrote | each `R` has a black-box test from the spec; each changed function has white-box tests against its control-flow graph (T-07, T-10) |
| T-05 | Partitions first | L10 slides 6, 7: cut where the behaviour changes; inputs that the program cannot tell apart are one partition; the partitions cover everything and never overlap; invalid input is a partition too; one value of each is enough, a second one tells nothing new | the partition table per input of the increment (`references/test_techniques.md` §2) with one test per partition; invalid partitions tested by the refusal (`pytest.raises`, `assertThrows`) |
| T-06 | Boundaries after partitions | L10 slide 8: faults sit at the edges, because somebody typed the comparison there; five values per partition (min, min+, nom, max−, max), three where there is no maximum; first the classes, then their edges; L09 slide 5: days 8 and 9 find the fault, days 0 and 7 pass over it | each boundary of T-05's table has its five (or three) values as tests; money and dates at the edge |
| T-07 | Loops zero, once, twice; the empty collection | L10 slides 4, 5: a loop without a fixed bound has endless paths, so three inputs stand for them: none, one, two passes; the empty list is the one that everybody forgets (`grade([])` divides by zero); L12 slide 9: skip it, go round once, go round many times | every loop in the diff has its three inputs; every function taking a collection has its empty-input test |
| T-08 | Negative tests: the six attacks, refused cleanly | L10 slide 9: leave it empty; letters in the numeric box; 5,000 characters where 64 fit; out of range (−3 or 999 as an age); one past the type (2,147,483,648); legal but not real (an age of 140, which only the specification rejects); the refusal is clean: a message that names the problem, no traceback for the user, nothing saved by half, and the server refuses it as well | the six per input field of the increment, the sixth written by a human |
| T-09 | The unit test's five properties and its name | L11 slide 3: automatic, atomic, a single responsibility, independent of any order, repeatable anywhere; slide 9: one behaviour per test, and a name that already is the failure message (`test_withdraw_more_than_balance_raises_value_error`); slide 8: fixtures build the state and take it down again, `parametrize` gives one row per partition | the new tests read against the five; names say unit, condition and expected outcome; no test depends on another's order (run the suite shuffled once) |
| T-10 | Coverage with its criterion named | L12 slide 2: method, statement, branch, condition: each asks more than the one before, and a report has to say which it means; slide 7: covering every edge is covering every branch, and one path can visit all nodes and still leave an edge out | the bound tool run with branch on (`--cov-branch`, JaCoCo branch, `-fprofile-arcs`); the number recorded as "branch NN% on <files>", never a bare percentage |
| T-11 | Uncovered? Go and look | L12 slide 4: a line that no test ran is a question: was the requirement understood? slide 6: the arrows may lead to a place that no input reaches; such code is removed or explained; slide 10: the dark corners are null, empty, negative and catch blocks | every uncovered region in the diff read and classified: a test written, dead code removed, or infeasible path documented |
| T-12 | No mandated percentage as the verdict | L12 slide 4: a floor to stand on, not a finish line; where a percentage is ordered, the number goes up and the protection does not; a line that ran was not necessarily checked | the profile's threshold acts as a floor that opens a task when crossed downward; passing it closes nothing |
| T-13 | Red first, for every fix and every new behaviour | L13 slide 3: write the list of tests; take one item, write its test and watch it fail; make it pass with as little code as possible; clean up while everything is green; slide 10: a failing test tells a machine when it may stop, so the agent never deletes or changes it | for each `R` and each fix (stage 2 D-04), the failing run's output quoted, then the passing run's |
| T-14 | Red needs a reader; the map of tests at risk | L13 slide 10: read the message and confirm that it failed for the predicted reason (Böckeler); give the agent the tests at risk before it changes code (Alonso et al.: 1.82% regressions with the map, 9.94% with the instruction alone) | the failure message quoted beside the prediction; the list of tests near the change (by the dependency graph) run before and after |
| T-15 | Generated tests gated, not trusted | L11 slide 10: Meta keeps a generated test only if it builds, passes repeatedly and raises coverage, and three in four do not survive; L09 slide 10: break the code and see what fails; ask whether the expected value came from the spec or from the code | each generated test: builds, passes 3 runs, fails when its behaviour is broken (mutate the line or revert the feature), its oracle traced to the spec |
| T-16 | Mutation or fault-first where the profile binds it | L11 slide 10: place a fault first and ask for the test that catches it (Foster et al.); on real functions the generated tests reached a mutation score of 40% (Huang et al.) | the mutation score for the changed modules, or one hand-made fault per `R` that the suite catches (`references/test_techniques.md` §6) |
| T-17 | Regression and smoke | L09 slide 9: regression runs the same tests again for a new reason: something that worked may have broken; the smoke test is a few of them, on every commit; all of them run every night, and before a release **(added)** | the smoke set named and under the ten-minute build; the full suite scheduled (stage 5 runs it before release) |
| T-18 | The test plan's five answers | L09 slide 9 (IEEE 829-2008): test items (which build, which version); features tested, and those NOT tested; tasks and owners, by name; schedule (machines, data, dates); risks (what you drop first) | the five lines in the project notes, updated per increment |

## B. Dynamic analysis (Lecture 15)

| id | Check | Rule | Pass |
|---|---|---|---|
| T-19 | The whole family, as bound | L15 slide 2: debugger, profiler, coverage, race detector, sanitizer and test runner all run the program and watch it; slide 3: static analysis warns too often, dynamic analysis reports too little, so a project runs both | profiler on the path behind each performance NFR; memory or leak check where the language needs it; race detector for concurrent code; results as numbers |
| T-20 | Sanitizers, one build each | L15 slide 7: ASan (out of bounds, use after free), MSan (uninitialised reads), TSan (data races); on average 73% slower, cheap enough for the whole suite; each one needs a build of its own **(added)** | for C/C++/Rust-unsafe code, the suite green under each sanitizer the profile binds; otherwise `n/a` with the language named |
| T-21 | Fuzz or property-based tests on inputs | L10 slide 10, L15 slide 10: the model writes the harness, the fuzzer finds the edge, and a person judges the crash (70% of them were false) | parsers, decoders, form handlers and public APIs of the increment have a fuzz target or a property test (hypothesis, fast-check, jqwik, `go test -fuzz`, cargo-fuzz); every crash read against the trace and the slice (slides 4, 6) before it is called a bug |
| T-22 | Traces: absent is not unreachable | L15 slide 4: a line that one trace lacks may still run with another input; coverage and profiles are traces that somebody has counted | an "uncovered" line is never declared dead from the trace alone; the static reading (stage 2) decides |
| T-23 | Precision kept; checks chosen from incidents | L15 slide 9: with 20% false alarms only 24% of the developers stay with a tool; they ask for security first, while reliability caused 65% of the incidents; the wrong warnings come switched on | the false-alarm rate of each dynamic and static tool recorded per run; a tool above 20% is re-tuned or re-scoped, never ignored; the checks on reflect stage 8's incident list |

## C. Security tests (Lecture 18; `references/security_checks.md`)

| id | Check | Rule | Pass |
|---|---|---|---|
| T-24 | Three attacks on your own product | L18 slide 3: open a private address while logged out and expect the way to the login page (302); log in as one user, put another user's number into the address and expect a refusal (403); slide 4: type `' OR '1'='1` into a field and expect it to be treated as data | the three run against the increment's routes, as automated tests where there is a server |
| T-25 | Every check on the server | L18 slide 3: every check runs on the server; whatever only the browser checks can be left out by whoever sends the request | each input of the increment has a server-side validation test (T-08's attacks sent directly to the API) |
| T-26 | Authorization on every request, after authentication | L18 slide 3: the name is a claim, the password is the proof, and what this user may do is checked on every request; the audit log keeps who did what and when | each protected route has a test with the wrong user, not only no user |
| T-27 | Sessions and secrets | L18 slide 3: the browser keeps only the session's id, and whoever holds it is that user; log in over encryption only; slide 4: a password is stored as a salted hash; **(added)** the hash is a slow one (bcrypt, scrypt, Argon2); a new id after login, an end at logout and after some time, the cookie flags `Secure`, `HttpOnly`, `SameSite`; keys in a secrets store, never in source or in a log | tests for logout invalidation and id reissue; a grep for plaintext password storage and logging; the secret scanner on test fixtures too |
| T-28 | Parameterised everywhere | L18 slide 4: name and password go to the query as parameters, so hostile input stays data; that holds for every query, not only for the attacked one; a tool reads the code for it before every merge | grep for string-built queries, shell calls and HTML concatenation in the diff; the SAST tool (stage 2 C-12) run |
| T-29 | The checklist for the risk profile | **(added)** the OWASP Top Ten as a list to walk along; the tests start with the risks that would hurt this product most | `references/security_checks.md` §4 walked for the rows `PROFILE.md` §7 makes relevant; each row pass, fail or `n/a` |
| T-30 | Security asked for and checked, not assumed | L18 slide 5: a security section in the prompt cut the confirmed findings from 51 to 24, and the worst one was still found only by hand (Andročec, arXiv'26); so ask for security, and then try to break in yourself | the prompt that generated the code carried the security section (stage 1 notes); T-24 run by a human or a separate session once per release |

## Gates

G-SCOPE: an acceptance test the owner cannot confirm. G-DATA: tests that need production-like personal data
(use synthetic data).

## Exit

The suite green locally and in CI with the same total; the branch coverage line per changed file; the
partition and boundary tables; the dynamic and security verdicts as numbers; traceability column 4 filled
with test ids, inputs and coverage per `R`. Then P-RELEASE.

## On failure

A failing test is a D-01 line (stage 2, table D): proved red, guarded, fixed, checked. A test is never
deleted or weakened to pass (Lab 6 §4); a flaky test is quarantined with a task and a date, not retried until
green.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-4-1 | Unit: `python3 tools/check.py`. Integration, system, acceptance: `python3 tools/browser_test.py [chromium, webkit, firefox] [parts]`; the parts are listed at its end, under `PARTS`. Smoke set: `flow`. A new test is kept only after a placed fault has made it fail. |
