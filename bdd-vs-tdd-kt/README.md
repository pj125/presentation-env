# BDD vs TDD – Knowledge Transfer (10 min)

A 10-slide Slidev deck (title, agenda, 7 content slides and a thank-you slide) with a working Python demo. Every slide uses the same
example: the **Start button** of a recording application, which generates a
Recording ID.

| Path | Content |
| --- | --- |
| [slides.md](slides.md) | The deck, including the speaker notes for each slide |
| [styles/index.css](styles/index.css) | Deck-only styles: navy/white, blue = TDD, green = BDD |
| [demo/](demo) | Python demo app, feature file, unit tests (TDD) and BDD tests |

## Build the slides

Run these inside the dev container from the repository root (see the main
[README](../README.md)):

```sh
npm run dev -- bdd-vs-tdd-kt/slides.md          # presenter view: http://localhost:3030/presenter
npm run export:pptx -- bdd-vs-tdd-kt/slides.md --output bdd-vs-tdd-kt/bdd-vs-tdd-kt.pptx
npm run export -- bdd-vs-tdd-kt/slides.md --output bdd-vs-tdd-kt/bdd-vs-tdd-kt.pdf
```

The PPTX export contains one image per slide, and the speaker notes are
attached to each slide.

Most slides reveal their content step by step on click (`v-click`). The
speaker notes list the clicks for each slide (`CLICKS (n): …`). Slidev's PPTX
export creates one PowerPoint slide per click step by default, which imitates
the animation. For one fully revealed slide per page, add `--with-clicks=false`:

```sh
npm run export:pptx -- bdd-vs-tdd-kt/slides.md --with-clicks=false --output bdd-vs-tdd-kt/bdd-vs-tdd-kt-final.pptx
npm run export:pptx -- bdd-vs-tdd-kt/slides.md --output bdd-vs-tdd-kt/bdd-vs-tdd-kt-final-clicks.pptx
```

## Timeline (10 minutes)

| # | Slide | Duration | Clock |
| --- | --- | --- | --- |
| 1 | Introduction: why BDD and TDD? | 0:30 | 0:00 – 0:30 |
| 2 | Agenda | 0:15 | 0:30 – 0:45 |
| 3 | Humor: "I was doing TDD in reverse" | 0:30 | 0:45 – 1:15 |
| 4 | What is TDD? (TDD = how do we develop and verify it?) | 1:15 | 1:15 – 2:30 |
| 5 | What is BDD? (BDD = what should the application do?) | 1:15 | 2:30 – 3:45 |
| 6 | The story of the Start button | 1:00 | 3:45 – 4:45 |
| 7 | **Practical BDD demo** | 2:45 | 4:45 – 7:30 |
| 8 | BDD, TDD and AI-assisted development | 0:45 | 7:30 – 8:15 |
| 9 | Summary and discussion | 1:00 | 8:15 – 9:15 |
| 10 | Thank you (stays up during answers) | 0:45 | 9:15 – 10:00 |

Slides 6 and 7 belong together. Slide 6 tells how the existing Start button
went through BDD, from the PO's request to the PO's acceptance. Slide 7 then
shows chapters 3–6 of that story live.

If the demo runs long, shorten slide 8. It is only an outlook.

## Demo guide

### What the demo contains

```text
demo/
├── recorder/core.py         RecordingManager: press_start(), press_stop(), new_recording_id()
├── recorder/gui.py          Tkinter window with a real Start button
├── recorder/simulate.py     Console fallback when no GUI is available
├── report.py                Cucumber JSON + HTML report for the Product Owner
├── features/start_recording.feature   The two Given-When-Then scenarios
└── tests/
    ├── unit/   TDD unit tests for new_recording_id()
    ├── bdd/    BDD at unit level: steps call RecordingManager directly
    └── gui/    BDD at GUI level: same feature, steps click the Tk Start button
```

**Be clear about which test level you are showing:**

- `tests/bdd` is a **simplified unit-level** demonstration. It checks the
  behavior through `RecordingManager` and needs no window.
- `tests/gui` is a **real GUI test**. It drives the actual Start button with
  `start_button.invoke()` and reads the labels the user sees. It is skipped
  automatically if Tkinter or a display is missing.

Both use the **same** feature file. This shows that BDD is not limited to
integration testing.

### Prepare (before the session)

Run these from the `demo/` folder:

```powershell
# Windows
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v                       # expect: 6 passed
```

```sh
# Linux / macOS / dev container
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

If `pip` is not found inside the activated venv, the venv was created without
pip, because `python3-venv` was missing at the time. The dev container image
includes it after a rebuild. Otherwise install it with
`sudo apt install python3-venv python3-tk`. Then recreate the venv:
`deactivate; rm -rf .venv` and repeat the commands above.

Open these before you start presenting:

1. An editor tab with `features/start_recording.feature`
2. An editor tab with `tests/bdd/test_start_recording.py`
3. A terminal in `demo/` with the venv activated
4. The app window: `python -m recorder.gui`, showing *Idle – no recording active*

To use **your real application** instead, keep the feature file unchanged and
point the step functions at your own code. The `Given` step creates or
attaches to the app. The `When` step presses or invokes the Start button. The
`Then` steps read the visible state.

### Run the demo (2:45)

| Time | Action | What to say |
| --- | --- | --- |
| 0:00 | Slide 7: Given/When/Then blocks | GIVEN = initial state, WHEN = user action, THEN = expected outcome |
| 0:20 | Slide 7: step definitions | Each sentence maps to one small Python function |
| 0:45 | Show the app window: *Idle* | "This is the initial state – our GIVEN" |
| 0:55 | Open `start_recording.feature` | The second scenario is the tester's question from the story |
| 1:05 | `pytest -v tests/bdd` | The test names are the scenario names – 2 passed |
| 1:20 | Press **Start** in the app | Status *Recording…*, ID such as `REC-7E541CE09452`, *Recordings created: 1* |
| 1:35 | Press **Start** again | Same ID, still 1 recording – exactly scenario 2 |
| 1:45 | *(if time)* `python report.py --open` | Chapter 6 of the story: the PO's view, green at unit **and** GUI level |
| 2:00 | Back to slide 7 | "The scenario checks **what** happens, not **how** the code works inside." |

### Cucumber JSON and HTML report (Product Owner view)

```sh
python report.py           # add --open to open it in the browser
```

The script runs the scenarios at both levels and writes:

- `reports/cucumber-unit.json` and `reports/cucumber-gui.json`: standard
  Cucumber JSON from `pytest --cucumberjson`. CI tools and Cucumber report
  plugins (for example in Jenkins or Azure DevOps) can read these files.
- `reports/bdd-report.html`: a self-contained page rendered from that JSON. It
  shows every scenario and step in plain English with ✔ passed, ✘ failed, or
  – not run. For a failure it also shows the assertion message. The script
  exits with 1 when a scenario fails, so it also works as a CI step.

Inside the dev container, `--open` finds no browser. Open the HTML file from
Windows Explorer instead: it is in the repository folder under
`bdd-vs-tdd-kt\demo\reports\`. The GUI level is reported as *not run* when
Tkinter or a display is missing.

To see the plain JSON for one level:
`pytest tests/bdd --cucumberjson=reports/cucumber.json`

### Optional: show a red scenario

To show that the scenarios catch a real bug, edit `press_start()` in
`recorder/core.py` and change `if self.active is None:` to `if True:`. Run
`pytest -v tests/bdd` again. Only the scenario *Pressing Start again while
recording is active* fails. Undo the change afterwards.

### Fallback: no GUI available

```sh
python -m recorder.simulate
```

Type `s` (Start), `s` again, then `q`. The console shows the same state
changes: one ID, which stays the same after the second Start, and
*recordings created: 1*. Tell the audience clearly that this is a
**simulation of the button**, not the real GUI.
