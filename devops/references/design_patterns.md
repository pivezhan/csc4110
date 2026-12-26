# Design patterns: when one fits, what it needs, what it costs

Load one row of §1, or the table of §2, when stage 1 (P-28 to P-30) or stage 2 (C-04, C-06) names it. A number in
brackets is a slide of [Lecture 7](../../docs/lectures/Lecture_07_Design_Patterns_interactive.html). The last column
leads to the page of Refactoring.Guru, for the days when a row is not enough.

A pattern is the outline of an answer that others have tried, and one word for it. It is neither a library nor code
to paste, and one that solves no problem of yours is a defect [3]. Three questions sort them [4]: how is an object
made (creational), how are objects put together (structural), how do they share the work (behavioural)? Peter Norvig
counted in 1996 that 16 of the 23 patterns almost disappear in a dynamic language, so the column on Python comes
before any class is written.

Sources: Gamma, Helm, Johnson, Vlissides, *Design Patterns*, 1994
(https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610);
Norvig, *Design Patterns in Dynamic Languages*, 1996 (https://norvig.com/design-patterns/); Shvets,
Refactoring.Guru (https://refactoring.guru/design-patterns).

## 1. The patterns, one row each

| Pattern | What it is for | Its parts | It may fit when | Look out for | In Python and JavaScript [34] | What it costs | More |
|---|---|---|---|---|---|---|---|
| **Singleton** (creational) [6 to 8] | one shared object for the whole program, such as a pool of connections, a cache, the settings | the class, its one object, everybody who asks for it | the same resource is opened in several places: three modules, three pools, thirty connections | a value that a parameter could carry; a test for "not made yet" that two threads can pass together; a `Settings()` somewhere that makes a second one | goes away: a module is loaded once, and `import` hands out the same one | global state: any function can change it, and tests get in each other's way | https://refactoring.guru/design-patterns/singleton |
| **Factory Method** (creational) [9 to 11] | a subclass says which class is built | Creator, ConcreteCreator, Product, ConcreteProduct (in the lecture: a tour and its guide) | the settings or a test should pick the class, and today a name stands in the middle of the code | a chain of `if kind == ...` in the creator: that is a simple factory, which has to be opened for every new kind | goes away: a dict from a name to a class | a class for every product, and one more step for the reader | https://refactoring.guru/design-patterns/factory-method |
| **Abstract Factory** (creational) [11] | makes a whole family whose members have to match, such as a French guide with a French map | one factory for each family, and the products | things that must not be mixed are made in different places | names of concrete factories outside the one place where the program starts; every new kind of product changes every factory | a module or a dict for each family | one factory for each family | https://refactoring.guru/design-patterns/abstract-factory |
| **Builder** (creational) [12, 13] | puts a complicated object together in steps, the same steps with different results | Mechanic (the book's Director), Builder, its kinds, the Bike they build | many optional parts, or an order that has to be kept: a query, a request, test data | two fields that are always there need a constructor and nothing else; one builder used for two bikes mixes their parts | shrinks: keyword arguments with defaults do the easy half | a class for each recipe, and an object that is unfinished for a while | https://refactoring.guru/design-patterns/builder |
| **Adapter** (structural) [14 to 16] | lets your code use a class whose methods have other names | Target, Adaptee, the Adapter (it is a Target and has an Adaptee), Client | a library from somebody else (payments, chat, cloud), or a second provider that should be able to replace the first | if one side is yours, change that side; the preparation that the other class needs before its call (first the needle down, then play) is what people forget | shrinks: if only a name differs, duck typing or a small function will do | one more class in the way, and a translation that ages with every new version of the library | https://refactoring.guru/design-patterns/adapter |
| **Facade** (structural) [17, 18] | one method in front of several parts that have to be called in an order | Facade, the classes behind it, Client | several callers repeat the same calls: reserve, charge, ship | a facade that forbids the direct way; one that grows until every rule of the shop is in it; a class around one other class is no facade | stays, often as a module with one function | it can fill up with things that belong elsewhere | https://refactoring.guru/design-patterns/facade |
| **Decorator** (structural) [19 to 21] | adds something to one object by putting another around it | Component, ConcreteComponent, wrappers that are a Component and hold one | options that would need a subclass for each combination: three options, three wrappers instead of seven subclasses; a log or a check of rights around a handler | a wrapper that forgets to hand the answer back; Python's `@decorator` is something else (PEP 318); the middleware of Express is this pattern | stays | an error passes through all the layers, and printing the object shows the outermost only | https://refactoring.guru/design-patterns/decorator · https://expressjs.com/en/guide/using-middleware/ · https://peps.python.org/pep-0318/ |
| **Proxy** (structural) [22 to 24] | stands in front of an object and decides when, and whether, the call gets there | Subject, RealSubject, Proxy, Client | an object that is expensive and often not needed; a route that needs a check of rights; an address that is asked for the same thing again and again | loading in the constructor, which is what it should avoid; two threads at the first call; taking it for a Decorator, which adds something while a Proxy controls the way in | stays | the caller no longer sees that something is slow, or old, or broken | https://refactoring.guru/design-patterns/proxy |
| **Strategy** (behavioural) [25 to 27] | several ways to do one job, and the caller chooses | Context (the elevator), Strategy, its kinds, Client | an `if` on the name of a method inside the object that uses it: ways to sort, to price, to export | classes around plain functions "to be safe"; mixing it up with State: here somebody outside chooses, there the object moves on by itself | goes away: a function is the strategy, and choosing one is an argument | in Java an interface and a class for each way | https://refactoring.guru/design-patterns/strategy |
| **Observer** (behavioural) [28 to 30] | tells everybody who signed up that something changed | Subject, Observer, its kinds | one change and a number of listeners that nobody knows in advance: notices, live pages, a log | handing over a result instead of the function itself; telling the others before the new value is stored; a listener that never signs off stays in memory (the lapsed listener) | stays as a design, though any function can be a listener | nobody may rely on the order; it is hard to see who caused what | https://refactoring.guru/design-patterns/observer · https://www.cs.kent.ac.uk/people/staff/rej/lycklama99.pdf |
| **State** (behavioural) [31 to 33] | the same call does something else, depending on the mode the object is in | Context (the microphone), State, one class for each mode | the same `if mode == ...` in several methods, and rules for what may come next: a paid order can still be cancelled with a refund, a shipped one cannot | a question for the class inside a method; one flag, such as `is_open`, needs no classes | stays: a function cannot say which mode comes next | a class for each mode, too much for a flag | https://refactoring.guru/design-patterns/state |
| **Composite** (structural) [4] | one part and a group of parts answer to the same call, such as a file and a folder | Component, Leaf, Composite | a test for "one or many?" before every call | the same test in the caller after all | a class that holds a list of its own kind | either every leaf carries methods it cannot use, or the caller has to know the difference | https://refactoring.guru/design-patterns/composite |

The lecture does not go through the others: Bridge, Prototype, Flyweight, Command, Iterator, Interpreter, Mediator,
Memento, Visitor, Template Method, Chain of Responsibility. Each has a page at
`https://refactoring.guru/design-patterns/<name>` in small letters with hyphens. If a project says it uses one, its
classes are compared with that page: which class plays which part, and does the page's "Applicability" hold?

## 2. Signs in the code (stage 1 P-30, stage 2 C-06)

Look for these in the code that the increment touches.

| What the code shows | What may help | Ask first |
|---|---|---|
| `if kind == ...`, `elif`, `switch (type)` to choose a class | Factory Method, or a dict | must the settings or a test be able to choose? |
| the same mark tested in several methods | State; Strategy if the caller chooses | is there a rule for what comes next? If not, keep the flag |
| an `if` on the name of a method inside one object | Strategy, in Python a function | whose choice is it? |
| one more subclass for every combination of options | Decorator | is it decided for each object, while the program runs? |
| something expensive made too early; the same check of rights in many places | Proxy | should the caller notice? |
| several callers with the same calls in the same order | Facade | are the parts fine, and only the order is a burden? |
| a library whose names do not fit yours; a second provider to come | Adapter | is one of the two sides yours? Then change it |
| the same shared thing made in many places | a module in Python, else Singleton | will there really be only one? |
| a constructor with many optional parts | keyword arguments; Builder if there is an order | does it have steps? |
| one change that several others have to hear about | Observer | may the sender not know them? |
| "is it one or many?" before every call | Composite | can both answer to the same call? |

A hit asks for a decision. "Used, and here are its parts" passes, and so does "left as it is, because ..."; silence
does not.

## 3. Reading generated code back [35]

Three questions, one line of evidence each:

1. **Are the arrows the ones that were drawn?** Every line of the diagram is in the code, with the right owner: a
   composition makes its part, an aggregation is handed it, a dependency keeps nothing. The code has no class,
   method or line that the diagram lacks; models like to invent some (Rahmanian et al.).
2. **Is there a test on a kind** (`if kind == ...`) in a creator, in the user of a strategy, in a method of a state?
3. **Does the language have it already?** Then the short form stands there, not five classes.

A model writes what it has seen most often, and it calls plain code a Singleton or a Factory (Pan et al.,
LLM4Code'25). The name of the pattern in the request changes the answer (Kjellberg et al., PROMISE'26). Seeing the
problem, giving it its name, drawing the diagram and paying the price stay with the engineer.
