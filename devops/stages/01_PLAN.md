# Stage 1: P-PLAN, the increment's spec

Turn the increment named in CURRENT RUN into something the later stages can check against: requirements
that a test can fail, acceptance tests in the user's words, the design read or drawn, every pattern named
with its roles and its cost, the architectural rule stated. Nothing is coded in this stage.

**The drawback this stage answers** (Lecture 7, slide 35): asked to "make it flexible", an assistant returns what it
has seen most often, five classes and a branch; asked for "Strategy; a function", it returns one line and the costs.
So the name belongs in the prompt, and the diagram too: paste the PlantUML and compare the answer with it, because
models draw relationships worst (Cámara et al., SoSyM'23) and invent elements (Rahmanian et al., arXiv'26). Stage 2
generates from this spec (GitHub Spec Kit, 2025; Thoughtworks Radar 33, 2025).

Lectures: 2 Requirements, 3 Lifecycle, 4 Agile, 5 UML, 6 Architecture, 7 Design Patterns, 8 SOLID; the numbers are
the slides of the page. References loaded only when a check names them: `references/design_patterns.md`,
`references/solid.md`.

## Entry

`PROFILE.md` current (hashes match). CURRENT RUN names the task id(s) and `R-` ids of the increment, or
G-SCOPE is open and this stage proposes them.

## A. Requirements (Lecture 2)

Apply to every `R-nn` in the increment. Record the table of §A-out as evidence.

| id | Check | Rule | Pass |
|---|---|---|---|
| P-01 | One duty per sentence, binding with "shall" | slides 22, 26: short and plain, one duty in few words, every sentence built alike; slide 14: "must" and "shall" bind, "should" is a goal to query (ISO/IEC/IEEE 29148 has "may" for an option) | every `R` is one sentence with one "shall", "should" or "may" |
| P-02 | What, not how | slides 4, 21, 25: name the wish and leave the way to the programmers; nothing on the look of a button, nothing on the inside of the code. A technical name in the sentence is a hint that the need behind it is still missing | no library, framework, widget, data structure or algorithm named in any `R` |
| P-03 | Functional shape | slide 10: when this happens, the system shall do that; a case in which nothing happens is written down as well (FR9 of the board game) | each functional `R` has trigger, actor and response |
| P-04 | Non-functional shape | slides 12 to 14: one of six qualities (security, privacy, usability, reliability, availability, performance), with a number or a standard, and with the conditions under which it holds | each NFR has quality, number or standard, and conditions; "secure", "fast", "user-friendly" alone fail |
| P-05 | Verifiable | slides 24, 26: it reads one way only, and a test can say yes or no; write one test for each requirement | every `R` names its acceptance test id (A-nn, §B) |
| P-06 | The day something goes wrong | slides 23, 25: wrong input, no network, a user who cancels, a player with too little money: the requirement says what happens then | each functional `R` has at least one error or alternative path written |
| P-07 | Consistent, feasible, unambiguous | slides 26, 27: no two of them clash; buildable with the time, the money and the technology at hand, so nothing "without mistakes"; one name for each thing; slide 22: no "fast", "appropriate" or "etc." | the increment's `R`s read in pairs; a search for the banned words |
| P-08 | Traceable and ranked | slides 23, 27: who asked, when, which version, which rank; must, should, could. What nobody asked for is gold plating (slide 21) | every `R` has origin and priority; an `R` with no origin goes to G-SCOPE |
| P-09 | Everybody who feels the system | slides 16 to 18: those who work with it, those who never touch it and still have a say, and the rules of the field; what the user has to do is an assumption and no requirement **(added)** | the three viewpoints answered for the increment; assumptions listed separately |
| P-10 | Validated with the owner | slide 24: read it back and ask whether this is what they want; a mistake found after delivery can cost a hundred times as much as on paper | the owner's answer recorded, or G-SCOPE open |

§A-out: `| R-id | text | kind | origin | priority | acceptance test | error path | status |`

## B. The increment (Lectures 3, 4)

| id | Check | Rule | Pass |
|---|---|---|---|
| P-11 | A sprint goal, not a list of stories | L04 slide 26: one sentence that says what the sprint is for; the stories may change, the goal may not | one sentence in CURRENT RUN |
| P-12 | Ready before planned | L04 slide 33: in order, with points, none blocked by another, with examples to test with and criteria to accept by. A criterion tells what somebody sees: "a card with too little money shows what is missing and buys nothing" | every `R` has an `A-nn` in that form (§B-out) |
| P-13 | Sized to capacity, people sign up | L04 slides 27, 32, 33: ideal hours × days × share of time; stories become tasks with hours; people sign up, nobody is assigned; stop when the next story would go past the limit | tasks listed with owner and hours; total within capacity |
| P-14 | Could be shipped | L04 slides 13, 14: working, tested and releasable, whether or not it is released; L03 slide 18: parts that meet only at the end meet too late | the increment can go through stages 3 to 6 on its own |
| P-15 | Definition of done applied | L04 slides 27, 28: what counts is the hours that remain, not the hours spent, so a story that is nearly done is not done; `PROFILE.md` §4 | the definition of done is the stage-9 close rule for this increment |
| P-16 | The model fits | L03 slide 27: requirements, risk, customer, parts and date decide, and most teams mix several models; slide 14: code-and-fix is for a tool that is thrown away tomorrow | the lifecycle choice in `plan.md` TARGET stands, or a change is proposed under G-SCOPE |

§B-out: `| A-id | R-id | Given | When | Then (what a user sees) | error path |`

## C. Design (Lectures 5, 6)

| id | Check | Rule | Pass |
|---|---|---|---|
| P-17 | A diagram exists for what the increment touches, as text | L05 slides 48, 49: PlantUML or Mermaid in the repository, so that a change of the drawing shows in the diff; slide 24: a class diagram leaves out the order of the calls and the inside of the methods | `.puml`/`.mmd` (or an exported PNG plus the source link) for the classes the increment changes |
| P-18 | The lines between classes are right | L05 slides 28 to 32, L07 slide 5: a hollow triangle for "is a"; a white diamond for "belongs to", where the part has a life of its own; a black diamond for "exists only in"; a dashed arrow for "needs for a moment", kept in no field. The delete test: throw the whole away and see whether the part is gone too | each connector in the increment's diagram passes the delete test and the is-a test |
| P-19 | Numbers, visibility, syntax | L05 slides 26, 27: `visibility name : type [how many] = start value`, with `+ # - ~`; slide 31: stand at one end and look across, the number counts for one object at your end; L07 slide 5: italics mean abstract | no number read as a total of the whole system; abstract and interface marked |
| P-20 | A use case for everything a user wants done | L05 slides 14 to 17: actors stand outside the box, and each use case has one; slides 21, 22: «include» happens every time, «extend» only sometimes; slides 40 to 45: the basic flow tells the good case, every other flow names its step, its condition and where it goes on; facts that can be checked stand before and after | each user-facing `R` has a use case or a written flow; the alternative flows are the error paths of P-06 |
| P-21 | The order is drawn when it matters | L05 slides 8, 9, 13: a structure diagram is a photograph, a behaviour diagram a film: the activity diagram shows the steps, its lanes the hand-offs, the sequence diagram the messages | present for any `R` that crosses two components or roles |
| P-22 | A rule and no decoration | L05 slide 5: the model stands beside the code and binds it; the team answers for it, and the build checks it | stage 2 check C-05 names how this diagram is checked against the code |
| P-23 | The architectural style is named with its constraints | L06 slides 27, 28: a style fixes the kinds of parts, what may join them, and the rules for shape and run. Break one rule and its promises are gone: a filter that shares a table, a lower layer that calls up | `PROFILE.md` §6 names the style and the one rule the increment must keep |
| P-24 | Arrows say what they are | L06 slides 8, 9: a sketch is good for talking and poor as a contract; name each arrow: a call that waits, an event, a message in a queue | every connector in the architecture view is labelled |
| P-25 | The change stays local | L06 slide 13: a new requirement touches a few modules and not all, and a fault stays near the place where it started | the files the increment will touch are listed and fall in one module, or the reason is written |
| P-26 | Coupling and cohesion measured where the increment lands | L06 slides 17 to 20: CBO counts the partners of a class in both directions; CF is the share of all possible links, inheritance left out, so that systems of any size compare; slides 23 to 26: LCOM4 counts the groups of methods that share a variable or a call; 1 is as it should be, 2 or more makes that many classes | CBO and LCOM4 (or the tool's equivalent) recorded for the classes touched; LCOM4 of 2 or more opens a design task |
| P-27 | Assumptions match | L06 slides 29, 30: before two parts are joined, write down what each believes about units, formats and who is in control; Mars Climate Orbiter was lost to pound-seconds that were read as newton-seconds | each new interface states units and formats |

## D. Patterns and principles (Lectures 7, 8)

| id | Check | Rule | Pass |
|---|---|---|---|
| P-28 | Every pattern claim has the problem, the roles and the cost | L07 slide 3: an outline of a tried answer, neither a library nor code to paste, and a defect where nobody needs it: no Builder for two fields, no Singleton for a value that a parameter can carry, no State for a single flag | `PROFILE.md` §6 row per pattern: the problem, which class plays which role, the cost accepted (load `references/design_patterns.md`, the pattern's row only) |
| P-29 | Absorbed by the language? | L07 slide 34: in Python a Singleton becomes a module, a Strategy a function, a Factory a dict; Builder and Adapter shrink to keyword arguments and duck typing; Decorator, Facade, State, Proxy and Observer stay | for each claim in Python or JavaScript, the column answered; a dissolved pattern is written in its short form |
| P-30 | Where a pattern may fit and none is claimed | `references/design_patterns.md` §2: a chain of `if kind ==`, a subclass for every combination, a library with other names, calls that every caller repeats in the same order | the signs looked for in the code the increment touches; each hit becomes a decision, "apply" with roles or "keep, because" |
| P-31 | SOLID on the design | L08 slide 3; `references/solid.md`: one reason to change, new cases in new files, subclasses that keep the promise of their parent, small interfaces, parts handed in | each principle answered for the classes the increment adds or changes; a violation opens a design task or is justified |
| P-32 | Classification question answered | L07 slide 4: creational, how is this object made? structural, how are the objects put together? behavioural, how do they share the work? | each pattern filed under its question |

## Gates

G-SCOPE: a requirement without origin, untestable, or new since the task was written. G-ARCH: a new style,
a new external dependency, a new interface to another team.

## Exit

§A-out and §B-out written to `STATE.md` (traceability column 1 filled with the design element per `R`);
`PROFILE.md` §6 current; the diagram source committed on the task branch; gates listed. Then P-CODE.

## On failure

A requirement that fails P-01 to P-10 is rewritten and read back to the owner; it does not enter stage 2
until P-05 passes. A connector that fails P-18 is redrawn before any code is generated from the diagram.

## Project notes (P-TAILOR, 2026-12-22)

| id | Note |
|---|---|
| N-1-1 | Requirements live in `plan.md` THE REQUIREMENTS. The diagrams are the Mermaid blocks in `README.md`: the files, and the messages between page and lecture. The content of a lecture is as taught (R-07): a check that asks for other content goes to the owner. |
