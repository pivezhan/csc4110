# Software Engineering, CSC 4110

[![The semester on one line](docs/share.jpg)](https://pivezhan.github.io/csc4110/)

The page of CSC 4110, Software Engineering, Wayne State University, Fall 2026. One timeline runs from the
first class to the final demos. Every stop opens its lecture, and carries its reading and its assignment.

- **25 lectures** of the semester, with pictures that move: click to zoom, point at a sentence to light
  up its part of the drawing, run the code on the slide.
- **24 readings**, 18 of them with what to look for.
- **51 exercises** inside the lectures and **4 assignments** to do on your own computer.
- **A board game** about functional and non-functional requirements, in Lecture 2 and on
  [a page of its own](https://pivezhan.github.io/csc4110/game/).
- **The team projects**, one picture for each. Behind it: the problem, what the team built, and what came out
  of it. A project's own name and its repository follow once its whole team has agreed.

The page is at <https://pivezhan.github.io/csc4110/>.

## Cite this work

If you use this material, please cite it:

> Pivezhandi, M. (2026). *Software Engineering (CSC 4110): Interactive Lectures*. <https://pivezhan.github.io/csc4110/>

```bibtex
@misc{Pivezhandi_Software_Engineering_CSC_2026,
  author = {Pivezhandi, Mohammad},
  title = {{Software Engineering (CSC 4110): Interactive Lectures}},
  url = {https://pivezhan.github.io/csc4110/},
  year = {2026}
}
```

The button "Cite this repository" on GitHub gives the same, from [CITATION.cff](CITATION.cff).

## AI-use statement

[Lecture 0](https://pivezhan.github.io/csc4110/#introduction-s16) asks for one with all work: which tool, and for
what. This is the one for this page and its lectures.

| Model | Made by | What for |
|---|---|---|
| Claude Opus 5.6, in Claude Code | Anthropic | the code, the tests and the texts of this repository, and the new drawings in the lectures |
| GPT Image 2 (`gpt-image-2`), through Codex with GPT-6.1 Terra | OpenAI | the 3D pictures, and most objects, people and scenes in the drawings; they show nobody real |
| Claude Opus 5, Opus 5.5, Fable 5 and Fable 5.1, in Claude Code | Anthropic | help with the lecture slides during the semester |
| [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2), Small | Lihe Yang and others | the depth in the pictures that lean with the pointer |

Dr. Mohammad Pivezhandi chose the content and taught it.

## Look at it on your computer

```sh
python3 tools/serve.py        # then open http://127.0.0.1:8000/
```

Python 3.9 or newer is all it needs.

## Share the board game

<https://pivezhan.github.io/csc4110/game/> holds the board game of Lecture 2 without the course page around it. Every
toss stops where the next requirement applies. With `#non-functional` at the end, the address opens the second board.
A page of yours can show the game in a frame, from a square of 350 pixels up:

```html
<iframe src="https://pivezhan.github.io/csc4110/game/" width="480" height="480" title="A board game about requirements"></iframe>
```

The build takes both boards out of the lecture: change them there, and the game follows. After that,
`python3 tools/thumbs.py game` takes the pictures again that a shared link shows.

## What is where

| Path | What it holds |
|---|---|
| [src/course.json](src/course.json) | the semester: every stop with its dates, ideas, reading, exercises and assignment |
| [src/lectures/](src/lectures) | the lectures, one `_interactive.qmd` file each, one block per slide |
| [src/teams.json](src/teams.json) | the twelve team projects |
| [docs/](docs) | the built site; the public page is [a copy of it](https://github.com/pivezhan/pivezhan.github.io/tree/main/csc4110) |
| [docs/game/](docs/game) | the board game on a page of its own: its look, its script and its pictures |
| [tools/](tools) | the build, the preview and the tests |
| [plan.md](plan.md), [prompt.md](prompt.md), [devops/](devops) | how it is developed |

```mermaid
flowchart TD
  look["page.css, page.js, pics/"] -- loaded by --> page
  course["src/course.json"] -- read by --> build["tools/build.py"]
  lectures["src/lectures/*.qmd"] -- read by --> build
  teams["src/teams.json"] -- read by --> build
  build -- writes --> page["docs/index.html"]
  build -- writes --> decks["docs/lectures/*.html"]
  player["lib/deck.css, lib/deck.js"] -- loaded by --> decks
  page -- opens in a frame --> decks
  decks -- "tell the slide and the way home" --> page
```

What the page and a lecture tell each other:

```mermaid
sequenceDiagram
  actor Visitor
  participant Page as page.js
  participant Lecture as deck.js, in a frame
  Visitor->>Page: click a picture
  Page->>Lecture: open the lecture at a slide
  Lecture-->>Page: slide
  Page->>Page: show the frame, note the slide in the address
  Visitor->>Page: click a free part of the bar
  Page->>Lecture: close the list or the enlarged picture
  Visitor->>Lecture: Next lecture
  Lecture-->>Page: lecture
  Page->>Lecture: open the next one
  Visitor->>Lecture: Home
  Lecture-->>Page: home
  Page->>Page: close the frame
```

## Change something

1. Edit `src/` for what the page says, or `page.css`, `page.js`, `lectures/lib/` and `game/` in `docs/` for how it
   looks and moves. The `.html` files in `docs/` are built; edit their sources instead. When another AI model
   helps, name it under `ai` in `src/course.json`, in the table above and in `CREDITS.md`; a unit test
   looks for every name in all three.
2. Build and test:

   ```sh
   python3 tools/build.py
   python3 tools/check.py                       # the unit tests, a second
   pip install -r requirements-dev.txt
   python3 -m playwright install chromium
   python3 tools/browser_test.py                # the browser tests, a few minutes
   ```

3. Commit on a branch, add a line to [CHANGELOG.md](CHANGELOG.md) and open a pull request. The
   [workflow](devops/ci.yml) builds and tests it again, in Chromium, WebKit and Firefox. It waits for the
   owner to switch it on: [plan.md](plan.md), gate G-CI.

## Name a project

Every project is on the page under a plain description. When all members of its team have agreed, its own name
and its repository can follow:

1. In `src/teams.json`, add the name and the date of the agreement: `"name": "..."`, `"agreed": "2026-12-24"`.
   The names wait in `drafts/teams.json`, which is only on the owner's computer.
2. If the team also wants to show its repository, add `"repo": "https://github.com/..."`. The project then has
   a button that leads there.
3. On the owner's computer, `python3 tools/build.py --draft` also builds the draft page with all names. Then test
   and commit as above.

## How it is developed

The project uses the DevOps loop of its own course (Lecture 20): plan, code, build, test, release, deploy,
operate, monitor. [plan.md](plan.md) holds the requirements, the tasks and the decisions that only the
instructor makes. [prompt.md](prompt.md) starts the next run. [devops/STATE.md](devops/STATE.md) keeps the
evidence: which command showed what, on which commit. The public history begins with version 1.12.1;
[CHANGELOG.md](CHANGELOG.md) tells what came before.

Two rules matter most. The lectures keep the content as it was taught, in this page's own words and with
pictures that move. A team project shows its name and its repository only after every member has agreed.

## Rights

The texts, drawings and pictures made for this page are under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), the licence in [LICENSE](LICENSE). Copy them, change them
and use them in a course of your own, as long as you [cite this work](#cite-this-work), link to the licence and say
what you changed.

The code is under the [MIT licence](LICENSE-CODE): the programs on the slides, everything in `tools/`, and the scripts
and styles in `docs/`. Anyone may use it with a citation: the copyright line, which names the author, the title and the
address, has to stay in every copy. Please [cite this work](#cite-this-work) as well, in the page or the paper that uses
the code.

The licences do not cover:

- What comes from others, such as photos, fonts, quotations and the texts and code that some slides follow.
  [CREDITS.md](CREDITS.md) lists it with its authors and their terms. Readings and videos belong to their authors.
- The classroom photo and the portraits of the people who taught the course. Please do not reuse them.
- The team projects. They belong to their teams.

AI models helped to make this material. What no person made may have no copyright
([Lecture 24, slide 17](https://pivezhan.github.io/csc4110/#responsibility-s17)), and then the licences ask for
nothing. Please cite it all the same.
