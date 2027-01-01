# Changelog

The newest version is first. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), the
numbers follow [Semantic Versioning](https://semver.org/). Version 1.0.0 is the first public one.

## [1.16.0] - 2026-12-31

### Added

- The board game of Lecture 2 has [a page of its own](https://pivezhan.github.io/csc4110/game/), which opens without the
  course page and is made to be shared. It holds both boards, functional and non-functional, every rule as a sentence
  that plays when somebody clicks it, and the chat room.
- It fits a phone, a laptop and the small square of a post, and it also works in a frame that allows no forms. A shared
  link shows a picture of the game. The page carries what X asks for to play it inside the post.
- The build takes both boards out of the lecture, so the two places stay the same.

## [1.15.0] - 2026-12-26

### Added

- The [MIT licence](LICENSE-CODE) for the code: anyone may use it. The line with the author, the title and the address
  stays in every copy, and the README asks for a citation as well.

## [1.14.0] - 2026-12-26

### Added

- A licence, [CC BY 4.0](LICENSE): anyone may reuse the texts, drawings and pictures made for this page and has to name
  it. The README says what the licence leaves out: what comes from others, the portraits and the classroom photo, the
  team projects, and the code. The About card names it, too.

## [1.13.0] - 2026-12-26

### Added

- A citation for everyone who uses the material: in the README, behind the button "Cite this repository" on GitHub,
  and a sentence on the About card that asks for it.

## [1.12.2] - 2026-12-26

### Changed

- Lecture 0 names the dates of the quizzes and the exams where its first two slides named the parts of the grade.
- The slides of Lecture 0 after slide 8 move up by two. Their addresses stay the same.

### Removed

- The two slides of Lecture 0 with the weights of the course and the letter scale. This is an information page, and a
  grading scale belongs to the syllabus of a semester.

## [1.12.1] - 2026-12-26

### Fixed

- In Safari, the address of a slide follows again after somebody has held an arrow key and run through a hundred slides
  in a few seconds.

## [1.12.0] - 2026-12-26

### Added

- After Run, a code window brings its answer into sight and the slide stays where it is. The window says that it is
  loading while Python is on its way.
- Sentences beside a terminal, a code window or a photo answer a click, too, and the two sentences of one step light
  up in turn.
- A small sign beside a program marks a line that a narrow window has wrapped.
- On a phone, Lecture 13, slide 9, shows beside the code which test asked for which lines.
- The four diagrams of the UML assignment open large with a click.
- Two fingers enlarge the start page and one finger moves it then, and on a small phone the name and the date of a
  picture show while a finger touches it.
- Tests for all of this: what a click lights keeps its contrast, the dice stay under the finger, the answer of a
  code window is in sight, no parked car covers a name, a click on the start page opens what was under the pointer,
  and both pages of the open book lie flat.

### Changed

- Sixteen fresh sessions of Claude checked the whole page: every claim against its source, every link, all 443 slides
  on a computer and on a phone, every step and click in two browsers, and the start page in 33 window sizes. Others
  repaired what they found, and a third group, which had written nothing, read the result twice.
- Real pictures stand in for the last line drawings: clocks with the hour that the slide names, gauges, a clipboard,
  a road with a closed branch, scales that tip.
- The class diagrams of Lecture 7 have a description of every class and arrow, their Java makes every object that it
  uses, and the diagrams of Lecture 5 have a word at every exit of a decision.
- On the start page nothing moves while the mouse is on its way. A picture grows once the mouse has rested on it, and
  its small signs stay where they are.
- Every book in the readings shows its title, on small phones in larger letters and without the author, and the bar
  above an open page shows the whole name.
- The Copy button of the assignments has a place of its own and covers no code.
- Few sentences still end with a single word on their last line: 43 on a phone instead of 308.

### Fixed

- Numbers, names and quotations that did not say what their source says, on about 60 slides; the years of 43 videos;
  links that led to another page than the one they name.
- The arrows under the board game say where they lead, also after one has clicked on the board by hand.
- Words on borders, lines that ended in the air, folded corners over other things, half-cut frames at the edge of
  about 125 drawings.
- On a phone, class diagrams kept their height but not their width, and their letters were narrow.
- In the readings, pages stayed empty after one had turned them forth and back.

## [1.11.2] - 2026-12-26

### Changed

- Three fresh sessions of Claude, which had not written the new words, read the 333 slides that had been reworded since
  version 1.8.0 and compared each with the slide as taught. What they found is repaired, on about 100 slides.
- New examples: a parcel locker (2/18), a route in three legs (3/27), a bike
  share (5/35), falling dominoes (6/16), seven bus lines (22/1 and 22/2) and a fee (23/5).
- The credits name the source of the loop in Lecture 14, slide 3.

### Fixed

- Plain mistakes, some of them older than this page: the share in Lecture 4, slide 32, is three quarters, not two
  thirds; the loop in Lecture 14, slide 3, now also ends for 0 and negative numbers; the reviewer in Lecture 17,
  slide 5, reads six lines a minute; 43.8 % of the citations in Lecture 24, slide 18, were right; the quotations of
  Dijkstra (9/5), Hoare (6/7) and Saint-Exupéry have their exact words; `autouse=True` stands where the text speaks of
  it (11/7).
- In a table on a phone, a line now ends between two words and never inside one (4/27).

### Added

- Tests look for a picture that is missing on a phone and for a word of a table in two pieces, and drive the route of
  Lecture 3, slide 27, and both cars of Lecture 5, slide 6.

## [1.11.1] - 2026-12-25

### Changed

- The process files in `devops/` say in their own words what the lectures teach: the stages, the reference lists for
  SOLID, code smells, design patterns, tests, security and delivery, and the list of drawbacks of generated code. The
  slide numbers are those of the public lectures. What no slide says is marked "(added)".
- The list of drawbacks goes from Lecture 0 to Lecture 20.

### Fixed

- Lecture 10, slide 5: the two longer paths pass the test of the loop again after each round, as in the graph on
  slide 4.

## [1.11.0] - 2026-12-25

### Added

- A click or a tap on a sentence plays its part of the drawing: the part lights up, builds itself once more, and the
  rest of the slide steps back until the next click. This works on every slide whose drawing has a part for the
  sentence. On a phone the slide scrolls to it.
- Two small arrows beside the step marks under every slide lead one step back or on, and the step plays. So do the
  arrow keys up and down.
- The drawings that play by themselves answer their sentences, too: the trip to Chicago, the two maps and the walk
  through the house begin again, and the board game plays the requirement.

### Changed

- A step mark now also plays the step when one goes back to it. Until now it only showed the step.
- The tests click every sentence of all 25 lectures, with a mouse and with a finger, and look for the light.

## [1.10.0] - 2026-12-25

### Added

- Two arrows and a toss under the board of Lecture 2, slides 10 and 11. An arrow leads to the next requirement or back
  to the one before, and names it: FR1 to FR10, NFR1 to NFR3. The dice are seeded, so every touch on Toss stops where
  the next requirement applies. The board shows the card of the requirement, what it does this time, and its sentence
  beside it.
- The card of each quality requirement stands on the board: a stopwatch for performance, a lock for security, two
  speech bubbles for robustness.
- Both slides have a door on the Assignments page.

### Changed

- The players take turns in every step, as the game demands. The requirements from FR5 on have a new order, the order in
  which the ten tosses meet them. The green homes all belong to Blue, so that a set pays double.
- The words on the cards are larger. On a phone the board, the arrows and the dice fit in one view.
- The tests play the game against a second copy of its rules, forwards, backwards and with two quick touches.

## [1.9.2] - 2026-12-25

### Fixed

- On a phone held upright, the words of 17 wide drawings were too small to read, among them slide 29 of Lecture 2.
  Their parts now stand one below the other, and four large UML diagrams keep a readable size and move sideways.
- On a phone held sideways, every slide shrank to a small card. It now takes the whole width, and one scrolls down. The
  bar of the page needs one row there instead of two.
- When a step shows something further down, the slide scrolls to it, also inside a drawing.
- The code in the two editor windows of Lecture 16, slide 3, fell apart in Safari, so also on every iPhone.

### Added

- Tests read every slide on four phone screens: no word is too small, beside the window or out of reach, and no slide
  is empty. A unit test does the same for each drawing before anything is built.

## [1.9.1] - 2026-12-25

### Added

- The board game of Lecture 2 has a door of its own on the Assignments page, under Requirements.

### Fixed

- A new version shows at once. The addresses of the lectures, scripts and styles now carry a mark of their content.
  Before, a browser could show a stored copy for up to ten minutes, even after a reload of the start page.
- "The demo in the lecture" on the page of the Git assignment opens its slide inside the page, like every other link.

## [1.9.0] - 2026-12-25

### Added

- The board game of Lecture 2 is a small game of its own that visitors can play. Slide 10: sets of three homes in one
  color, railway stations, airports, toll roads, a park and chance cards. Whoever tosses the dice sees the rule of the
  square where the token stops, written as a requirement, and the game does what the rule says.
- Slide 11 shows how well the same game runs. Two players sit at the table, and only the one whose turn it is can toss.
  A stopwatch measures how long a token needs to its new square; the limit is one millisecond. A chat room refuses
  every illegal input and says why.
- Browser tests compare every toss with the rules, and check the turns, the stopwatch and the chat room.

### Changed

- Slides 23, 25 and 27 of Lecture 2 use the same game: a flight from one airport to the other.
- The slide player waits until a drawing that plays has finished, then it shows the next step.

## [1.8.0] - 2026-12-25

### Changed

- Every lecture and exercise is in words of this page's own: titles, sentences, labels in drawings and the
  descriptions of the pictures. What a slide says is as taught.
- New examples and drawings: a program that times a kettle, with every Git command run
  again (Lecture 1); chats, dice and a message on its way (5); a café, a bookstore, a kiosk and a soccer league (6); a
  museum tour, an elevator, a turntable (7); a post office, speakers, a library desk (8); a points card (10); a bank
  account (11); a jury and four graphs (12); a waiting line (13); a file that may be missing (14); a coin machine (15);
  a timetable (17); the bill of an engineer and a search through IDLE, the editor of Python (21); a shift plan and
  twelve letters (22); flower pots (23).
- `CREDITS.md` says what the lectures still follow: the order of the topics, a few examples, books and open texts.

### Fixed

- The numbers of prime paths, edge pairs and reachable nodes in Lecture 12 were computed anew for the new graphs.

## [1.7.2] - 2026-12-25

### Fixed

- In five drawings (2/26, 17/4, 21/1, 23/5 and 23/7) a word or a sign touched the edge of its box. They have room now.
- The browser test waits until the page knows the size of its window, and clicks only on words that show.

## [1.7.1] - 2026-12-25

### Changed

- The later lectures name what they build on, too: Lecture 17 the course and the research of Amiangshu Bosu, Lecture 21
  the book of Václav Rajlich, Lecture 24 the slides of Highline College. Short examples in Lectures 7, 8, 11, 12, 14, 15
  and 23 name where they come from. `CREDITS.md` lists them all. What the slides say is the same.

## [1.7.0] - 2026-12-25

### Added

- A click or a tap beside an open page closes it, and so does Escape: a reading, an assignment, a project, About or the
  AI-use statement. The visitor is back where it was opened, on a view or at the slide of a lecture. In a lecture, the
  list of slides and an enlarged picture close the same way.

### Changed

- About and the AI-use statement lie on top of a lecture. Before, they closed it.
- Saeed has a new portrait, on the first page and in Lecture 0.

### Fixed

- In very tall windows, such as a large tablet held upright, the projects showed only their picture. Their words waited
  for a picture that stays close to them.

## [1.6.0] - 2026-12-24

### Added

- An AI-use statement: every model that was used, and what for. The first page and the first slide of every lecture
  name the two main ones and lead to it; `README.md` and `CREDITS.md` name them all.

### Changed

- About stands in the bar, next to the line with the AI models. In a narrow window both stand at the bottom, where the
  words about a picture never reach them.

### Fixed

- `tools/browser_test.py` runs every part, also after one that fails.

## [1.5.0] - 2026-12-24

### Added

- A house to walk through (Lecture 6, slide 3). Pick a room: somebody walks there through the doors, and the
  dimension lines show its size. The plan has the five bedrooms and the study that the client asks for.

### Changed

- The rest of that slide shows real things, too: a pipe, a washing machine, a tin of paint, the timber frame, the
  finished house, and the same house after years of changes.

### Fixed

- The small house on the title slide of Lecture 6 had no front door, and its two halves were not connected. It is a
  model in the manner of slide 3 now, with doors, and its line of 12 m measures the house.
- In Chrome and Edge, a click with the mouse left a ring around the clicked part of a drawing.

## [1.4.0] - 2026-12-24

### Added

- Two maps of one town to drive on (Lecture 5, slide 6): one car crosses the bridge, the other one ends in the river.
- Lectures 1 to 6 name what they build on: the earlier course, the board game, the class examples, the trip, and the
  use case of the cash machine with its licence, the Eclipse Public License 1.0.

### Changed

- On 24 more slides the large drawing is a picture of the real thing: the café, a house from the empty lot to the
  roof, a cash machine, a radio and its board, a temple, a car on its way through the factory, a probe over Mars.
- The people who taught the course have their own portraits in the lectures, too, and the lab grader is called that.
- People in the drawings look like their role. A cap, a headset or a magnifier belongs to the portrait.
- Some sentences of Lectures 1 to 6 have words of their own now. They say the same as before.

### Fixed

- In some drawings an object lay on a face, for example on the coach's (Lecture 4, slide 18).
- On phones, the first slide of twelve lectures and slide 3 of Lecture 19 had a large empty strip.
- The browser test `ways` took a line that is fully transparent for one that lies on a word.

## [1.3.0] - 2026-12-24

### Added

- The people who taught the course have their portraits beside their names on the first page.
- Drawings to play with: throw the dice of the board game (Lecture 2, slide 10), pick a route and watch the car
  drive to Chicago with its hours and miles (Lecture 3, slide 2).
- Browser tests: `scenes` for these drawings, `staff` for the portraits.

### Changed

- The ten versions of one swing (Lecture 2, slide 6) hang on real trees, and the trip to Chicago
  runs over a satellite picture.
- On 225 slides the small drawn signs, such as a house, a lock or a server, are pictures of real objects. An object
  that is pointed at moves, and comes closer where it has the room.
- The browser test `people` counts people and objects separately and runs in four parts.

## [1.2.1] - 2026-12-24

### Fixed

- On iPhones and in Safari every bullet of the lectures stood there twice. In the other browsers the three
  numbered lists of Lecture 0 had lost their numbers.

### Added

- A browser test, `bullets`: one sign in front of every point, on a phone and on a computer.

## [1.2.0] - 2026-12-23

### Changed

- No picture lies on a word any more, not even for a moment. The chosen picture grows only as far as the words
  around it allow, and its neighbours move aside. The names wait until every picture has landed: between two
  views, and while a lecture opens out of its picture or goes back into it.
- A reading and the page about the author come up from below as solid paper. Nothing shows through them.
- The lines from the pictures to their dates stop at words.
- The ring that shows where the keyboard is lies inside the picture.
- People in the drawings of the lectures grow to the side that is free.
- In a very low window, such as a small phone held sideways, the pictures stand without names. The name of the
  chosen one stands below them.
- A book too small for its title and its author shows the title alone.
- In low windows all assignments wind along the line, because the small ones among them had become dots.

### Fixed

- On some phones held sideways the first page stayed empty.
- On phones, long texts below the pictures reached into the names above them.
- On phones, the timeline rearranged itself behind a lecture that was opening.
- A lecture that was reached with the arrows closed into the picture of the lecture before it.

### Added

- Browser tests that look for covered words, and for words that do not come back: `words1` to `words4`, `ways1` to
  `ways3`, `windows1` and `windows2`, `captions`, `people`.

## [1.1.0] - 2026-12-23

### Added

- The twelve team projects: a photo for each, and behind it the problem, what the team built and what came out
  of it. They stand under a plain description. A project's own name and its repository follow once its whole
  team has agreed.
- The project photos in [CREDITS.md](CREDITS.md), and a test that keeps the names of teams that have not agreed
  out of the repository.

## [1.0.1] - 2026-12-23

### Fixed

- Lectures 2 to 6 and 17: a second reader compared the new wording of 1.0.0 with the slides as taught. In 31
  slides a technical term had gone or the meaning had shifted; the terms are back.
- Missing credits: Robert C. Martin and Mike Cohn in Lecture 4, Terry Quatrani in Lecture 5, the IEEE glossary in
  Lecture 2.

## [1.0.0] - 2026-12-23

The page is public: <https://pivezhan.github.io/csc4110/>.

### Added

- [CREDITS.md](CREDITS.md): every photo with its author and licence, the texts that two lectures follow, the
  fonts and their licence.
- Tests that keep out e-mail addresses, logos, photos without a credit and fonts without a licence.

### Changed

- Lectures 2 to 6 and 17: some lines have new wording, and more slides name whom they follow. The content is
  the same.
- The students in the classroom photo are blurred.
- The Git handout and the terminals use made-up accounts.
- The font of the lectures has a name of its own, Lecture Sans, as the licence of Source Sans asks.

### Removed

- E-mail addresses and the logo of the university.

## [0.3.0] - 2026-12-23

The timeline returns, now with the 3D pictures on it.

### Added

- One timeline from 1 September to the final demos. Every stop opens its lecture; a book and a pencil on the
  picture open its reading and its assignment.
- Four tabs: Lectures, Assignments, Readings, Projects. At a stop they switch between its lecture, its
  assignment and its reading.
- All 25 lectures as new `_interactive` files: slides build themselves step by step, drawings and photos zoom,
  a sentence lights up its part of the drawing, terminals type, code runs in the slide.
- 24 readings, most of them with what to look for, 49 exercises that open their slide, and 4 assignments with code
  to copy.
- A Home icon on every view.
- One page for the projects, without a timeline: a photo for each, and behind it the problem, what the team
  built and what came out of it. A link to its repository can follow. No project shows before its team agrees.
- The classroom as the background of the first view.
- This repository: the build, unit tests, browser tests, the DevOps loop, and a workflow that waits to be
  switched on.

### Changed

- The lectures keep their wording. Only their pictures changed, and small print is a little darker, so that
  everybody can read it.
- Nothing scrolls on the timeline, from a small phone to a large screen. On a laptop every reading, assignment
  and project fits its window, too.
- The first view loads in 0.8 seconds on a home connection and in 2.3 seconds on a slow phone connection. What is
  hidden loads when somebody opens it, and phones get small pictures.

### Removed

- Everything about marks, and the quiz hints in the lectures. Lecture 0 keeps the rules of the course as they were
  taught.

### Fixed

- Arrowheads that were missing in three lectures, because several drawings shared one name for them.

## [0.2.0] - 2026-12-22

### Added

- One screen with 24 moving 3D pictures instead of a page to scroll, the teaching assistants with their roles,
  and one openly licensed photo for each team project.

### Removed

- The timeline.

## [0.1.0] - 2026-12-22

### Added

- The first draft: the semester as the history of a Git repository.
