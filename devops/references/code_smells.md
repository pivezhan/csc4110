# The code-smell dictionary

Load one group at a time, when stage 2 (check C-07) or stage 4's review of test code names it. Every row
gives the **signal** a run can look for without judgment (a count, a grep, a tool rule), the **move** that
removes it (Fowler's refactoring, by its catalogue name) and the **link**. A smell is a reason to look, not a
verdict (Fowler & Beck): the evidence line records the signal's number and the decision: refactored, or kept
with the reason.

The catalogue is Fowler & Beck's, 2nd edition (2018), 24 smells, in the five groups refactoring.guru uses
for the 1st edition's 22; the two editions' names are both given where they differ. Rows marked **(course)**
are the ones that the course names; the lecture and slide follow the mark.

Sources: Martin Fowler, *Refactoring*, 2nd ed., chapter 3 (the catalogue: https://refactoring.com/catalog/);
refactoring.guru, *Code Smells* (https://refactoring.guru/refactoring/smells); the lectures named per row.

## How to run the dictionary (stage 2, C-07)

1. Run the metric tools `PROFILE.md` §3 binds (complexity, duplication, lint) once; keep the output.
2. For each group below, read the Signal column against the output and the diff of the increment, not the
   whole repository (the whole repository once, at P-TAILOR, as a baseline).
3. Record one evidence line per smell found: the signal's number, the file and line, the move applied or
   the reason kept.
4. A smell inside code the assistant generated in this run is refactored in this run; a pre-existing one
   becomes a task in `plan.md` unless it is in the increment's own files.

## Group A: Bloaters (things that grew too large)

| Smell | Signal (count, grep, rule) | Tool rule examples | Move (Fowler) | Link |
|---|---|---|---|---|
| Long Method / Long Function **(course: Lecture 14, cyclomatic complexity)** | a function over ~50 lines, or cyclomatic complexity over 10, or nesting depth over 3 | radon `cc` grade C or worse; pylint `R0915 too-many-statements`, `R0912 too-many-branches`; eslint `complexity`, `max-lines-per-function`, `max-depth`; PMD `CyclomaticComplexity`; lizard `CCN > 10` | Extract Function; Replace Temp with Query; Decompose Conditional; Replace Conditional with Polymorphism | https://refactoring.guru/smells/long-method |
| Large Class | a class over ~300 lines, or more than ~10 public methods, or more than ~7 fields | pylint `R0902 too-many-instance-attributes`, `R0904 too-many-public-methods`; eslint `max-lines`; PMD `TooManyFields`, `TooManyMethods` | Extract Class; Extract Superclass; Extract Subclass | https://refactoring.guru/smells/large-class |
| Primitive Obsession | money, ids, units, phone numbers, dates carried as `str`/`int`/`float`; tuples with positional meaning; magic strings compared with `==` | grep for repeated literal strings used as type tags; `mypy --strict` reveals `str` where a NewType belongs | Replace Primitive with Object; Replace Type Code with Subclasses; Introduce Parameter Object | https://refactoring.guru/smells/primitive-obsession |
| Long Parameter List | more than 4 parameters, or boolean flags that switch behaviour | pylint `R0913 too-many-arguments`, `R0917 too-many-positional-arguments`; eslint `max-params`; PMD `ExcessiveParameterList` | Introduce Parameter Object; Preserve Whole Object; Remove Flag Argument; Replace Parameter with Query | https://refactoring.guru/smells/long-parameter-list |
| Data Clumps | the same 3+ fields or parameters appear together in several signatures or calls | grep the parameter names across `def`/`function` lines; a parameter object candidate | Extract Class; Introduce Parameter Object; Preserve Whole Object | https://refactoring.guru/smells/data-clumps |

## Group B: Object-orientation abusers

| Smell | Signal | Tool rule examples | Move | Link |
|---|---|---|---|---|
| Switch Statements / Repeated Switches **(course: Lecture 07, the simple factory's `if kind ==`)** | an `if/elif` or `switch` on a type tag with 3+ arms, and the same tag tested in more than one place | grep `if kind ==`, `elif .*type ==`, `switch (.*type)`, `isinstance(` chains; pylint `R1702 too-many-nested-blocks`; eslint `no-nested-ternary`, `default-case` | Replace Conditional with Polymorphism; Replace Type Code with Subclasses; Strategy or State (see `design_patterns.md`); in Python or JavaScript, a dict of functions | https://refactoring.guru/smells/switch-statements |
| Temporary Field | a field that is `None`/`null` except in one path; `if self.x is not None` guards around it | grep `is not None` on the same attribute in several methods | Extract Class; Introduce Special Case (Null Object) | https://refactoring.guru/smells/temporary-field |
| Refused Bequest | a subclass that overrides inherited methods to do nothing or raise `NotImplementedError`; a subclass using few of its parent's members | grep `raise NotImplementedError` in subclasses; pylint `W0223 abstract-method` | Push Down Method/Field; Replace Subclass with Delegate; Replace Superclass with Delegate | https://refactoring.guru/smells/refused-bequest |
| Alternative Classes with Different Interfaces | two classes doing the same job with different method names (`save`/`persist`, `fetch`/`load`) | compare public method sets of sibling classes | Change Function Declaration (rename); Move Function; Extract Superclass | https://refactoring.guru/smells/alternative-classes-with-different-interfaces |
| Loops (2nd ed.) | hand-rolled loops that build a list, filter or sum | pylint `R1729 use-a-generator`, `C0200 consider-using-enumerate`; eslint `prefer-const` with `for` over arrays | Replace Loop with Pipeline (comprehension, `map`/`filter`/`reduce`) | https://refactoring.com/catalog/replaceLoopWithPipeline.html |

## Group C: Change preventers

| Smell | Signal | Tool rule examples | Move | Link |
|---|---|---|---|---|
| Divergent Change **(course: Lecture 08, single responsibility)** | one class or module changed in commits that have unrelated reasons; `git log --format= --name-only` shows it in every kind of change | `git log --since=<sprint> --name-only` counted per file; a file in the top of the list for two different features | Split Phase; Move Function; Extract Function; Extract Class | https://refactoring.guru/smells/divergent-change |
| Shotgun Surgery | one small change touched many files; the same constant or rule appears in several places | the diff of one task touching more than ~5 files for one reason; grep duplicated literals | Move Function; Move Field; Combine Functions into Class / into Transform; Inline Function; Inline Class | https://refactoring.guru/smells/shotgun-surgery |
| Parallel Inheritance Hierarchies | creating a subclass of `A` always requires a subclass of `B` (`XHandler` for every `XModel`) | name pairs across packages | Move Function; Move Field; collapse one hierarchy | https://refactoring.guru/smells/parallel-inheritance-hierarchies |
| Global Data (2nd ed.) | module-level mutable variables, singletons holding state, `global` statements | pylint `W0603 global-statement`, `W0604 global-at-module-level`; eslint `no-implicit-globals`, `no-var` | Encapsulate Variable; Encapsulate Record | https://refactoring.com/catalog/encapsulateVariable.html |
| Mutable Data (2nd ed.) | mutable default arguments; shared lists or dicts mutated from several places; a value changed after it is read | pylint `W0102 dangerous-default-value`; ruff `B006`; eslint `no-param-reassign` | Encapsulate Variable; Split Variable; Separate Query from Modifier; Remove Setting Method; Replace Derived Variable with Query; Change Reference to Value | https://refactoring.com/catalog/separateQueryFromModifier.html |

## Group D: Dispensables

| Smell | Signal | Tool rule examples | Move | Link |
|---|---|---|---|---|
| Comments (as deodorant) | a comment that explains *what* the next lines do; commented-out code; a `# TODO` without an issue | grep `^\s*#.*(TODO\|FIXME\|HACK)`; grep commented-out code (`^\s*# \w+\(`); eslint `no-warning-comments` | Extract Function (named for the comment); Rename Variable; Introduce Assertion | https://refactoring.guru/smells/comments |
| Duplicate Code **(course: Lecture 14 names duplication among what static analysis finds)** | the same lines in two places; two functions differing only in a literal | pylint `R0801 duplicate-code`; `jscpd`; PMD CPD; SonarQube duplication % | Extract Function; Pull Up Method; Form Template Method; Slide Statements | https://refactoring.guru/smells/duplicate-code |
| Lazy Class / Lazy Element | a class or function that does nothing its caller could not do in one line; a wrapper with one method that delegates | a class with one method and no state; pylint `R0903 too-few-public-methods` (read with care, a data class is allowed) | Inline Class; Inline Function; Collapse Hierarchy | https://refactoring.guru/smells/lazy-class |
| Data Class | a class with only fields and accessors, operated on from outside | `@dataclass` whose fields are read and written by other modules' functions | Move Function (behaviour into the class); Encapsulate Record; Remove Setting Method. Fowler: a data class is fine as a plain record; the smell is behaviour living elsewhere | https://refactoring.guru/smells/data-class |
| Dead Code | unreachable branches; unused functions, imports, parameters, variables; feature flags that are always on | `vulture`; pylint `W0611 unused-import`, `W0612 unused-variable`, `W0613 unused-argument`; eslint `no-unused-vars`, `no-unreachable`; `tsc --noUnusedLocals` | Remove Dead Code | https://refactoring.guru/smells/dead-code |
| Speculative Generality | an abstract class with one implementation; a parameter never used; a hook never called; "for future use" | grep `ABC`/`abstract` with one subclass; pylint `W0613 unused-argument` | Collapse Hierarchy; Inline Function; Inline Class; Change Function Declaration; Remove Dead Code | https://refactoring.guru/smells/speculative-generality |

## Group E: Couplers

| Smell | Signal | Tool rule examples | Move | Link |
|---|---|---|---|---|
| Feature Envy | a method that reads another object's fields more than its own | count attribute accesses per receiver inside a method; PMD `LawOfDemeter` as a proxy | Move Function; Extract Function then Move Function | https://refactoring.guru/smells/feature-envy |
| Inappropriate Intimacy / Insider Trading (2nd ed.) | two classes reaching into each other's private fields (`obj._field`); bidirectional references | grep `\._[a-z]` on another object; pylint `W0212 protected-access` | Move Function; Move Field; Change Bidirectional Association to Unidirectional; Hide Delegate; Replace Subclass with Delegate | https://refactoring.guru/smells/inappropriate-intimacy |
| Message Chains | `a.b().c().d()`; three or more dots reaching through objects | grep `\)\.\w+\(\)\.\w+\(\)\.` ; PMD `LawOfDemeter` | Hide Delegate; Extract Function; Move Function | https://refactoring.guru/smells/message-chains |
| Middle Man | a class whose methods mostly delegate to one other class | more than half of a class's methods are one-line delegations | Remove Middle Man; Inline Function; Replace Superclass with Delegate | https://refactoring.guru/smells/middle-man |
| Incomplete Library Class | helper functions that exist only to patch a library's missing method, scattered through the code | grep repeated wrappers around the same library call | Introduce Foreign Function; Introduce Local Extension | https://refactoring.guru/smells/incomplete-library-class |
| Mysterious Name (2nd ed.) | one-letter or abbreviated names outside loops (`tmp`, `data2`, `getinvcdtlmt`); names that lie | pylint `C0103 invalid-name`; eslint `id-length`; a name review in stage 2's code review | Change Function Declaration; Rename Variable; Rename Field | https://refactoring.com/catalog/renameVariable.html |

## Group F: Smells the course ties to generated code

Taken from the closing slides of the lectures; the signal is what to look for in an assistant's output. See
`vibe_coding_drawbacks.md` for the source each claim cites.

| Smell | Signal | Lecture | Move |
|---|---|---|---|
| The commonest shape, not the fitting one | a pattern where a function would do (Strategy as five classes in Python); ceremony copied from Java | Lecture 07, slide 35 | collapse to the language's shorthand (see `design_patterns.md`, column "absorbed by the language") |
| The simple factory in disguise | `if kind == ...` inside a creator or a strategy user | Lecture 07, slides 11 and 35 | Replace Conditional with Polymorphism, or a dict of constructors |
| Invented elements | a class, method or connector in the code that the diagram does not have, or a connector drawn one way and coded another | Lecture 07, slide 35 (Cámara et al., SoSyM'23; Rahmanian et al., arXiv'26) | read the code back against the diagram; remove or draw |
| Almost right | code that passes the happy path and fails the boundary | Lecture 07, slide 35 (Stack Overflow 2025, two in three) | stage 4's boundary inputs (Lecture 10) before the code is believed |
| Known weakness | an injection, a hard-coded secret, an unchecked input in generated code | Lecture 07, slide 35 (Veracode 2025: 45% of samples) | stage 2's secret scan and stage 4's security tests |

The same kind of row for the other lectures (thin relationships, assertions read off the code, happy-path
tests, false crashes, anchored reviews, missing authorization, unread workflow steps) is the table in
`vibe_coding_drawbacks.md` §2, kept there so this dictionary stays short.
