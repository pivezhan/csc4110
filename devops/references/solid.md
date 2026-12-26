# SOLID: five questions to put to every change

Load this file when stage 1 (P-31) or stage 2 (C-06) names it. A number in brackets is a slide of
[Lecture 8](../../docs/lectures/Lecture_08_SOLID-Design_interactive.html).

A principle is a question for the moment a change arrives. It is no law for every class: an abstraction nobody needs
is one more file to read [4]. Every row below therefore ends in a decision, "changed" or "kept, because there is no
second kind yet".

What the principles fight has four names (Martin, 2000) [2]: **rigidity**, one edit drags others behind it;
**fragility**, something breaks far away from the edit; **immobility**, a part cannot be reused without its friends;
**viscosity**, the wrong way to change the code is the quick one.

| Letter | The question [3] | A sign of trouble in the code | A way out | What it costs |
|---|---|---|---|---|
| **S** | How many reasons does this class have to change? | one method saves the user and also sends the mail [6]; a class name with "and" or "manager" in it; two groups of methods that share no field; more than ten collaborators | a class per reason; the caller hands the parts in [5, 6] | more classes, and somebody has to connect them [5] |
| **O** | Can the new case come in as a new file? | the chain of `if kind == …` that grows with every kind of mail [8]; the same `isinstance` ladder in three places | an abstract method that every kind answers for itself, such as `price()` [7, 8] | an abstraction and a class per kind; two kinds that never grow do without [7] |
| **L** | Would a caller notice that it got the subclass? | an override that throws, or does nothing; the mono speaker that changes both sides when only one was asked for [9, 10] | brothers under one parent instead of parent and child [9] | a tidy looking family tree is given up [9] |
| **I** | Does this caller use everything it has to know? | an implementer that can only answer "not supported", such as `play()` of a book [11, 12] | one small interface per kind of caller [11, 12] | more names to learn [11] |
| **D** | Does the plan know the names of its parts? | the class builds its own detail in the constructor, such as a remote that creates its gate [14] | hand the part in; both sides know only an interface [13, 14] | an interface, and one place in the program that puts the parts together [13] |

Two pairs that look alike: O brings a new kind in, D turns an arrow round. L is about keeping a promise, I about
asking for less.

## The same five questions for generated code [15]

Models draw single classes well and the lines between them badly (Xiao et al., arXiv'26, 29 models on 50 design
tasks). So name the principle in the request, give the diagram along, and read the answer with one question per
letter:

| Letter | Ask the generated change |
|---|---|
| S | Is there one reason for each class? |
| O | Did it add, or did it open old code? |
| L | Does every subclass still do what its parent says? |
| I | Is there a method that nobody calls? |
| D | Which side names the other? |

What the assistant cannot know is which change will come next. That stays with the person who talks to the customer.

Sources: Martin, 2000, *Design Principles and Design Patterns*
(https://staff.cs.utu.fi/~jounsmed/doos_06/material/DesignPrinciplesAndPatterns.pdf); Martin's five
articles via the Web Archive (SRP https://web.archive.org/web/20150905081024/http://www.objectmentor.com/resources/articles/srp.pdf,
OCP https://web.archive.org/web/20150905081105/http://www.objectmentor.com/resources/articles/ocp.pdf,
LSP https://web.archive.org/web/20150905081111/http://www.objectmentor.com/resources/articles/lsp.pdf,
ISP https://web.archive.org/web/20150905081110/http://www.objectmentor.com/resources/articles/isp.pdf,
DIP https://web.archive.org/web/20110714224327/http://www.objectmentor.com/resources/articles/dip.pdf);
Liskov & Wing, TOPLAS'94 (https://doi.org/10.1145/197320.197383); Xiao et al., arXiv'26
(https://arxiv.org/abs/2601.07602).
