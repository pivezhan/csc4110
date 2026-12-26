# Test techniques, as tables a stage can load one section at a time

A number in brackets is a slide of the lecture that the heading names, as the page shows it: Lectures
[9](../../docs/lectures/Lecture_09_Testing_interactive.html),
[10](../../docs/lectures/Lecture_10_Testing-Inputs_interactive.html),
[11](../../docs/lectures/Lecture_11_Unit-Testing_interactive.html),
[12](../../docs/lectures/Lecture_12_Test-Coverage_interactive.html),
[13](../../docs/lectures/Lecture_13_TDD_interactive.html) and
[15](../../docs/lectures/Lecture_15_Dynamic-Analysis_interactive.html). What is marked **(added)** is common practice
that no lecture teaches; stage 4 asks for it when a project needs it.

## 1. What a test is, and the levels (Lecture 9)

| Term | What it means [slide] |
|---|---|
| A test | three steps: feed it one chosen input, compare the result with an answer that was written down before the run, say nothing on a match and shout on a difference [5] |
| The oracle | that answer; it comes from the specification, and the engineer owns it [5, 10] |
| Mistake, fault, failure, error | what somebody did; the wrong code it left behind, which lies still until something runs it; what the user then sees; how far the result is off. A bug report tells of a failure. Repair as far up this chain as you can [3] |
| Verification, validation | is it being built right? asked after every phase, against that phase's own paper. Is it the right thing? asked against what the customer wanted [4] |
| Black box | the tester has the specification and never opens the code; anybody can write such a test, and it outlives a rewrite [6] |
| White box | the tester has the code, every `if` and every loop; it is compared with its own design, never with the customer's wish [6] |
| Blind spots | the black box misses a back door that no specification mentions; the white box misses a rule that nobody coded, such as a lock-out. Both together leave no gap [6] |
| Unit test | one function or one class, by its programmer, from the code; everything else is a stub or a mock, so a failure names the place [7, 8] |
| Integration test | what runs between two parts. A test that touches a real database, the network or another class of yours is one, however small it is [7, 8] |
| System test | the whole product against its specification, by a test group, from outside [7]; load, speed and ease of use are tried here as well **(added)** |
| Acceptance test | the customer decides, in their own setting and with their own data [7] |
| Beta test | real users in places nobody imagined; it is none of the four levels [7] |
| Regression test | the same tests once more, because something has changed; not a level either. The nearer to the code a fault is caught, the fewer levels have to run again [7, 9] |
| Smoke test | a few quick tests at every commit [9] |
| Full regression | all of them, every night [9]; with very many tests, those near the change and a sample of the rest **(added)** |
| Pyramid, trophy | two drawings of how many tests of each kind. Both come down to cost: a test of one second is kept, one of ten minutes dies [8] |
| Test plan (IEEE 829-2008) | five answers: which build is tested; what is tested and what is not; who does it, by name; when, on which machines, with which data; what is dropped first when time runs out [9] |
| Avoid or survive | reviews and tests keep a fault from being shipped; a rollback and a second machine help when one gets through [2] |

## 2. Choosing inputs (Lecture 10)

| Technique | Rule [slide] | How to write it down |
|---|---|---|
| Try everything | impossible: two 32-bit numbers make 2^64 pairs, 584,000 years at a million tests a second [2] | never claimed |
| Control flow graph | one node for each block that runs in one go, one arrow for each jump; a loop decides as well [3] | the graph of every changed function that decides something |
| Path | one complete way from the entry to an exit [4] | one test for each path, while there are few |
| Loops | without a fixed limit the paths never end, so three inputs stand for all of them: the body is skipped, entered once, entered again, and the second pass meets what the first one left behind. The empty list is the one that people forget [4, 5] | three inputs for each loop |
| Equivalence partitions | cut the inputs where the behaviour changes; inside a class the program cannot tell them apart. Every input belongs to one class, the invalid ones too, and what the specification does not mention is a class of its own. One value for each class, because a second one finds nothing new [6, 7] | `\| input \| class \| rule in the specification \| the one value \| test id \|` |
| Boundary values | faults gather where somebody typed `<` or `<=`. First the classes, then their edges, five values for each: the least, the one above it, one in the middle, the one below the most, the most; three if there is no most. Points card: 199 and 200, 1499 and 1500 [8] | five rows for each class |
| Good and bad input | good input works, bad input is refused cleanly [9]: a message names the problem, no traceback reaches the user, nothing is left half written **(added)** | both, for each input |
| Six attacks | nothing at all; letters in a box for numbers; 5,000 characters where 64 fit; an age of −3 or 999; 2,147,483,648, one past the type; an age of 140, which only the specification can refuse [9] | six rows for each field; a person writes the sixth |
| Prime paths | the simple paths that cannot grow any more: a finite stand-in for the endless paths of a loop [Lecture 12, 9] | for the hardest function only |
| Decision tables, state tables, pairs **(added)** | for a requirement that is a table of rules or that has modes | that table is the test plan |

## 3. The unit test (Lecture 11)

| Term | Rule [slide] |
|---|---|
| Unit | one function or one class, so that a failure names one place [2] |
| Five properties | it runs without a hand on the keyboard; it decides PASS or FAIL by itself; it checks one behaviour; it gives the same answer in any order, alone or with the rest; and in any place, on a laptop or on the server at three in the morning [3]. The fourth breaks first. Speed belongs to another list, FIRST |
| Five parts of every framework | the runner finds the tests and runs them (`pytest`); the case is the smallest thing that can fail (a `test_` function); the fixture is the known state, put back afterwards (`@pytest.fixture`); the suite shares a fixture; the formatter writes the report (`-q`, `--junitxml`) [4] |
| How a test is found | by its name: `test_*` in `test_*.py` [5, 7] |
| The refusal | `with pytest.raises(ValueError):`, and `match=` for the message; `assertThrows` in JUnit. An account with 100 refuses a withdrawal of 101 [5] |
| Assertions | `assert actual == expected`, and pytest prints both sides. JUnit wants the expected value first: `assertEquals(expected, actual)`. There is none for a property such as "positive"; write the expression [6] |
| Fixtures | the lines before `yield` set up, the lines after it clean up, also when the test has failed. The name of the parameter plugs the fixture in. It runs for every function, unless `scope` says class, module, package or session [8] |
| `parametrize` | a row for each class of inputs and for each edge; every row is a test with its own name, so one failure does not hide the next [8] |
| Name | the unit, the condition, the expected outcome: `test_withdraw_more_than_balance_raises_value_error`. Months later this line is all there is [9] |
| One reason to fail | count behaviours, not `assert` lines. The first one that fails ends the test; pytest has no `assertAll` [9] |
| Stand-ins **(added)** | a stub gives a fixed answer, a mock also notes how it was called, a fake is a small working replacement |
| Flaky test | it fails somewhere else each time [3]; set it aside with a task and a date, before the team learns to look away **(added)** |
| Time limit | pytest itself has none: `pytest-timeout` [7] |
| Generated tests | Meta keeps one only if it builds, passes every time and raises the coverage; three in four do not get through [10] |

## 4. Coverage (Lecture 12)

| Criterion | What it asks [2] | Worth knowing |
|---|---|---|
| Method | was every method called? | cheapest and weakest |
| Statement, line | did every line run? | the number that most tools print; it is full before the decisions are [3] |
| Branch, decision | did every decision go both ways? | edge coverage on the graph; an `if` without `else` has an arrow that belongs to no line [7] |
| Condition | was each part of a condition true once and false once? | in `x or y`, a true `x` means that `y` never runs [3] |
| Pairs of edges, prime paths | every path of two edges; every simple path that cannot grow | each step up contains the ones below and costs more tests [7 to 9] |
| All paths | every way through? | one loop, and they never end [2, 9] |

All branches means all lines, and not the other way round; neither says anything about conditions or paths. The
arrows may lead to a place that no input ever reaches [6]. So a dark line may be dead code: take it out, or write down
why it stays.

The number says that a line ran. It does not say that anybody looked at the result, and it knows nothing about a wish
that nobody coded [4]. That makes it a floor and no verdict: go and look at what stayed dark. A percentage by decree
lifts the number and protects nothing [4].

The order of work: choose the criterion, read off the graph what has to be visited, then write tests that visit it
[7]. A loop is skipped, taken once and taken many times [9]; the largest number of rounds and one more are
**(added)**. Tools: coverage.py for lines and, with `--branch`, for branches; JaCoCo and gcov count every jump inside
a condition as a branch **(added)**.

## 5. The test first (Lecture 13)

| Step | Rule [slide] |
|---|---|
| The list | write the behaviours down on paper and take one at a time, until the list is empty [3] |
| Red | write one test and watch it fail; the message names what to write next [3, 4]. A test that passes at once has asked for nothing new **(added)** |
| Green | the smallest thing that makes it pass; two lines, not the class [3, 4] |
| Refactor | while everything is green the design may change. People skip this step, and then there is no design [3] |
| Again | every few minutes, so the cause of a red is never far away [3] |
| Never | a line of code that no red test asked for [5]; a failing test deleted, or bent to suit the code [10] |
| What it is | a way to design that leaves tests behind. A test that is hard to write says something about the code: six mocks are six dependencies [5, 7] |
| Does it pay? | four teams at IBM and Microsoft had 40% to 90% fewer defects and, by their managers' estimate, needed 15% to 35% more time; case studies and no experiment (Nagappan et al., 2008) [8] |
| With an agent | you write the list and the expected values, it writes the code, and a failing test tells it when to stop. Red proves only that the test ran: open the message and see whether it failed for the reason you expected. Tell it which tests are at risk: 1.82% regressions, against 9.94% with "do TDD" and 6.08% with nothing [10] |

## 6. Dynamic analysis (Lecture 15)

| Tool | What it finds [slide] | Rule |
|---|---|---|
| Debugger, profiler, coverage, race detector, sanitizer, test runner | what happened in one run with one input [2] | green says nothing about the other inputs. Static analysis warns too often, dynamic analysis too rarely, so run both [3] |
| Trace | what ran, in order: by hand, with `print`, from a hook (`sys.settrace`), or inside the binary (Pin, Valgrind) [4, 5] | what a trace does not show may still be reachable [4] |
| Slice | the statements that can change one variable at one point: from the text for every run, from a trace for one run [6] | for a bug it is the list of suspects; followed forward from a secret it shows where the secret can go |
| AddressSanitizer | access outside an object, use after free, leaks. It guards a strip beside every object and stops on the line that did it; 73% slower on average [7] | one build each: ASan; MSan for memory that nobody has set; TSan for two threads on the same data. The suite runs under each |
| Pin, Valgrind | the running binary, without its source; about 2.5 and 8.3 times as slow as without [8] | the cost decides what you can watch |
| Fuzzing | crashes from random and mutated inputs; the model writes the harness, the fuzzer finds the edge [10; Lecture 10, 10] | 70% of the crashes from generated drivers were false, so read each one against the trace and the slice [10] |
| Properties **(added)** | hypothesis, fast-check, jqwik and proptest make inputs for a rule that always has to hold | a person writes the rule |
| Mutation **(added)** | change the code on purpose and count the tests that notice; 40% on real functions [Lecture 11, 10] | the score of each changed module, or one fault by hand for each requirement |
| Precision | with 20% false alarms only one developer in four keeps a tool; people asked for security first, and reliability caused 65% of the incidents [9] | write down each tool's share of false alarms; choose the checks from your own incidents |
