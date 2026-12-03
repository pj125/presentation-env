---
theme: ../theme
title: BDD vs TDD – Understanding Behavior-Driven and Test-Driven Development
info: |
  10-minute internal Knowledge Transfer session for Python developers and testers.
  One running example: the Start button of our recording application.
transition: slide-left
mdc: true
layout: default
variant: black
class: kt-water
themeConfig:
  footer: BDD vs TDD – Knowledge Transfer
---

<RxLogo class="kt-hero-logo" on="dark" />

<div class="kt-hero">
  <div class="kt-eyebrow">Knowledge Transfer · 10 minutes</div>
  <h1><span class="kt-bdd">BDD</span> vs <span class="kt-tdd">TDD</span></h1>
  <div class="kt-sub">Understanding Behavior-Driven and Test-Driven Development</div>
</div>

<!--
⏱ 0:30 (0:00 – 0:30)

SAY:
- Hi everyone. In the next ten minutes I'd like to share two practices we keep hearing about: TDD and BDD.
- We all test our software. Tests give us fast feedback and protect quality when the code changes.
- But there is a classic gap between what the business wants and what we implement. Code can be green in every test and still do the wrong thing.
- We'll use one example for the whole session: the Start button in our recording application. Press Start, a recording begins, and a Recording ID is created.
- So the question for today is: how do we build the RIGHT functionality, and how do we build it CORRECTLY?
- Small spoiler (point to the title colors): "the right functionality" is where BDD helps (green). "Correctly" is where TDD helps (blue). Keep those two colors in mind.

TRANSITION: Here's how the next nine minutes are organized.
-->

---
layout: agenda
class: kt-navy
---

# Agenda

1. What is TDD?
2. What is BDD?
3. The Start button: story & live demo
4. BDD, TDD and AI
5. Summary & discussion

<!--
⏱ 0:15 (0:30 – 0:45)

SAY:
- Quick overview: after a small confession, the two ideas, TDD and BDD.
- The main part is our own Start button: first its story, then a live demo.
- Then a short look at AI-assisted development, and we finish with a question for you.

TRANSITION: But first, a small confession.
-->

---
layout: center
variant: black
class: kt-navy
---

<div class="kt-joke">
  <div class="kt-joke-emoji" v-click="1">🙃</div>
  <h1>"I was a proud TDD developer…<br><span v-click="1">until I realised I was doing it <span class="kt-red">in reverse</span>."</span></h1>
  <p v-click="2">Code first. Tests later. Everything green. So happy.</p>
</div>

<!--
⏱ 0:30 (0:45 – 1:15)
CLICKS (2): 1 = punchline "until I realised…", 2 = "Code first. Tests later…"

SAY (keep it light – this is the ice-breaker):
- "Before we start, a small confession."
- "For years I felt great: write the code, it works, write the tests – all green. I thought I was doing TDD."
- "Then I actually read how TDD works… and – oh sh… – I'd been doing it backwards the whole time." (pause for the laugh)
- "Code first, tests later. That's reverse TDD. My tests only confirmed what I had already built – bugs included."
- "So let me show you what the real thing looks like."

TRANSITION: Let's start with TDD.
-->
---
layout: default
---

<div class="kt-head">
  <h1>What is TDD?</h1>
  <span class="kt-tag tdd">Test-Driven Development</span>
</div>

<div class="kt-cols" style="grid-template-columns: 340px 1fr">
<div>
  <svg viewBox="0 0 340 290" width="300" height="256" style="display:block;width:300px;height:256px;margin:0 auto">
    <defs>
      <marker id="kt-arrowhead" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="#94a3b8" />
      </marker>
    </defs>
    <g fill="none" stroke="#94a3b8" stroke-width="3" marker-end="url(#kt-arrowhead)">
      <path d="M 210.7 58.6 A 100 100 0 0 1 269.5 160.5" />
      <path d="M 228.8 230.9 A 100 100 0 0 1 111.2 230.9" />
      <path d="M 70.5 160.5 A 100 100 0 0 1 129.3 58.6" />
    </g>
    <circle cx="170" cy="50" r="40" fill="#e5484d" />
    <circle cx="256.6" cy="200" r="40" fill="#1fa463" />
    <circle cx="83.4" cy="200" r="40" fill="#2f80ed" />
    <g fill="#fff" font-family="Arial, Arimo, sans-serif" font-weight="700" text-anchor="middle">
      <text x="170" y="47" style="font-size:14px">RED</text>
      <text x="170" y="62" style="font-size:9px">write a failing test</text>
      <text x="256.6" y="197" style="font-size:14px">GREEN</text>
      <text x="256.6" y="212" style="font-size:9px">minimum code</text>
      <text x="83.4" y="197" style="font-size:13px">REFACTOR</text>
      <text x="83.4" y="212" style="font-size:9px">clean up</text>
    </g>
    <text x="170" y="150" text-anchor="middle" font-family="Arial, Arimo, sans-serif" style="font-size:12px" fill="#64748b">repeat in</text>
    <text x="170" y="166" text-anchor="middle" font-family="Arial, Arimo, sans-serif" style="font-size:12px" fill="#64748b">small steps</text>
  </svg>
  <div class="kt-cycle-legend">
    <div><span class="kt-pill red">RED</span>Write a test that fails – the feature does not exist yet</div>
    <div><span class="kt-pill green">GREEN</span>Write the minimum code to make the test pass</div>
    <div><span class="kt-pill blue">REFACTOR</span>Improve the code while all tests stay green</div>
  </div>
</div>
<div>
<div v-click>
  <div class="kt-step-title"><span><span class="kt-red">①</span> Red – test first</span><span class="kt-result kt-red">✗ ImportError: new_recording_id</span></div>

```python
# tests/unit/test_recording_id.py
def test_recording_id_has_expected_format():
    assert re.fullmatch(r"REC-[0-9A-F]{12}", new_recording_id())

def test_each_recording_id_is_unique():
    ids = {new_recording_id() for _ in range(1000)}
    assert len(ids) == 1000
```

</div>
<div v-click>
  <div class="kt-step-title" style="margin-top:10px"><span><span class="kt-bdd">②</span> Green – just enough code</span><span class="kt-result kt-bdd">✓ 2 passed</span></div>

```python
# recorder/core.py
def new_recording_id() -> str:
    return f"REC-{uuid.uuid4().hex[:12].upper()}"
```

</div>
  <div v-click class="kt-step-title" style="margin-top:10px"><span><span class="kt-tdd">③</span> Refactor – rename, add docstring, tidy up</span><span class="kt-result kt-bdd">✓ still green</span></div>
</div>
</div>

<div v-click class="kt-banner tdd" style="margin-top:10px">
  <ph-target /><b class="kt-key">TDD</b>= How do we develop and verify it?<span class="kt-banner-sub">Developing and verifying functionality through tests</span>
</div>

<!--
⏱ 1:15 (1:15 – 2:30)
CLICKS (4): 1 = Red code, 2 = Green code, 3 = Refactor, 4 = key message

SAY:
- TDD means: we write the test BEFORE the implementation.
- It works in a short loop called Red – Green – Refactor (point to the cycle).
  - RED: write a small test for behavior that doesn't exist yet. Run it. It fails – that's good, it proves the test can fail.
  - GREEN: write the minimum code to make it pass. No gold-plating.
  - REFACTOR: now improve names and structure. The tests are our safety net, so they must stay green.
- Our example: the app needs a Recording ID. First I write two tests: the ID has the format REC plus 12 hex characters, and 1,000 IDs are all different.
- Run them: red, because new_recording_id doesn't exist.
- Then one line of code with uuid4 – both tests pass. Then I tidy up.
- Key message (banner): TDD = HOW do we develop and verify it? A developer practice, most commonly done with unit tests, using pytest or unittest in Python. It answers: does my code work?

TRANSITION: But "my function returns a nice ID" doesn't tell us whether the USER gets what they expect. That's where BDD comes in.
-->

---
layout: default
---

<div class="kt-head">
  <h1>What is BDD?</h1>
  <span class="kt-tag bdd">Behavior-Driven Development</span>
</div>

<div class="kt-cols" style="grid-template-columns: 330px 1fr">
<div>
  <div class="kt-label">One shared understanding</div>
  <div class="kt-amigos">
    <div class="kt-amigo"><ph-briefcase />Business<span>What is needed?</span></div>
    <div class="kt-amigo"><ph-code />Developer<span>How to build it?</span></div>
    <div class="kt-amigo"><ph-bug-beetle />Tester<span>What can go wrong?</span></div>
  </div>
  <div v-click="1" class="kt-converge"><ph-arrow-down /></div>
  <div v-click="1" class="kt-card bdd" style="text-align:center;padding:7px 10px">
    <b class="kt-bdd">Shared scenarios in plain language</b><br>
    <span style="font-size:11.5px">readable by everyone · executable as tests</span>
  </div>
<div v-click="2">
  <div class="kt-label" style="margin-top:14px">Gherkin: Given – When – Then</div>
  <div class="kt-gwt-legend">
    <div class="g"><b>Given</b>the starting situation</div>
    <div class="w"><b>When</b>the user does something</div>
    <div class="t"><b>Then</b>the expected result</div>
  </div>
</div>
</div>
<div v-click="3">
  <div class="kt-label">Our example in Gherkin</div>

```gherkin
Feature: Recording Management

  Scenario: Generate Recording ID when Start is pressed
    Given the application is running
    And no recording is currently active
    When the user presses the Start button once
    Then a new recording should be initiated
    And a unique Recording ID should be generated
```

  <ul v-click="4" class="kt-dots bdd" style="margin-top:12px">
    <li style="font-size:13px">Describes <b>behavior</b> the user can observe – no code, no UI details</li>
    <li style="font-size:13px">Written <b>before</b> development, together with business and testers</li>
    <li style="font-size:13px">Tools like <b>pytest-bdd</b> turn each line into an automated check</li>
  </ul>
</div>
</div>

<div v-click="5" class="kt-banner bdd" style="margin-top:10px">
  <ph-users-three /><b class="kt-key">BDD</b>= What should the application do?<span class="kt-banner-sub">From the user's perspective</span>
</div>

<!--
⏱ 1:15 (2:30 – 3:45)
CLICKS (5): 1 = shared scenarios, 2 = Given-When-Then, 3 = our Gherkin example, 4 = bullets, 5 = key message

SAY:
- BDD stands for Behavior-Driven Development. It grew out of TDD, but the focus moves from "does this function work" to "does the application behave as expected".
- The important part is collaboration (left side): business, developers and testers agree on concrete examples BEFORE we write code. Business says what's needed, developers how to build it, testers what can go wrong.
- We write those examples in a simple format called Gherkin: Given – When – Then.
  - GIVEN: the starting situation.
  - WHEN: what the user does.
  - THEN: what we expect to happen.
- Here's our Start button as a scenario (read it out loud). Notice: no Python, no class names, no button IDs. A product owner can read this and say "yes, that's correct" – or "no, we forgot something".
- And with a tool like pytest-bdd or Behave (Cucumber is the same idea in Java/JavaScript), this text becomes an automated test. You'll see that in the demo.
- A common myth: "BDD is only for integration or UI tests." Not true – behavior can be checked at any level, including a fast unit test. The demo shows exactly that.
- Key message (banner): BDD = WHAT should the application do, from the user's perspective. TDD = HOW do we develop and verify it. They don't compete – they complement each other.

TRANSITION: Enough theory – let me tell you the story of a feature we already have: the Start button.
-->

---
layout: default
---

<div class="kt-head">
  <h1>The story of the Start button</h1>
  <span class="kt-tag bdd"><ph-book-open-text /> One feature, the BDD way</span>
</div>

<div class="kt-story">
  <div class="kt-chapter req">
    <div class="dot">1</div>
    <div class="who"><ph-briefcase /> Product Owner</div>
    <b>The request</b>
    <p>"Press Start once – a recording starts with a unique ID."</p>
    <div class="mini note">As a user I want to start recording with one click</div>
    <span class="artifact">user story</span>
  </div>
  <div v-click class="kt-chapter talk">
    <div class="dot">2</div>
    <div class="who"><ph-users-three /> PO · Dev · Tester</div>
    <b>The conversation</b>
    <p>Tester asks: <i>"What if Start is pressed twice?"</i></p>
    <div class="mini sticky"><b>Rule:</b> Start while recording → keep the same recording</div>
    <span class="artifact">rules + examples</span>
  </div>
  <div v-click class="kt-chapter spec">
    <div class="dot">3</div>
    <div class="who"><ph-file-text /> Whole team</div>
    <b>The scenarios</b>
    <p>Examples written as Given-When-Then: <b>Start once</b> and <b>Start again</b></p>
    <div class="mini code"><i>Given</i> nothing recording<br><i>When</i> Start is pressed<br><i>Then</i> a new ID exists</div>
    <span class="artifact">.feature file</span>
  </div>
  <div v-click class="kt-chapter red">
    <div class="dot">4</div>
    <div class="who"><ph-x-circle /> pytest-bdd</div>
    <b>Red first</b>
    <p>Scenarios run before any code exists – and fail</p>
    <div class="mini code"><span class="r">FAILED</span> Start once<br><span class="r">FAILED</span> Start again<br>no step code yet</div>
    <span class="artifact">✗ 2 failed</span>
  </div>
  <div v-click class="kt-chapter tdd">
    <div class="dot">5</div>
    <div class="who"><ph-code /> Developer</div>
    <b>Build with TDD</b>
    <p><code>new_recording_id()</code>, then <code>press_start()</code> – Red, Green, Refactor</p>
    <div class="mini cycle"><span class="kt-pill red">RED</span><span class="kt-pill green">GREEN</span><span class="kt-pill blue">REFACTOR</span></div>
    <span class="artifact">unit tests</span>
  </div>
  <div v-click class="kt-chapter done">
    <div class="dot">6</div>
    <div class="who"><ph-seal-check /> Product Owner</div>
    <b>Accepted</b>
    <p>All scenarios green – PO reads the report and approves</p>
    <div class="mini report"><span>✔</span> Start once<br><span>✔</span> Start again<br><small>unit + GUI level</small></div>
    <span class="artifact">✔ green report</span>
  </div>
</div>

<div class="kt-story-foot">
  <div v-click class="kt-card" style="border-color:var(--kt-amber);background:#fff8eb">
    <h3><ph-lightbulb /> The edge case came from a conversation – not from a bug report.</h3>
    <p>Chapter 2 is where BDD pays off: questions are answered <b>before</b> anyone writes code.</p>
  </div>
  <div v-click class="kt-banner navy" style="justify-content:center">
    <ph-play-circle />Now let's see it live
  </div>
</div>

<!--
⏱ 1:00 (3:45 – 4:45)
CLICKS (7): chapters 2–6 one per click (chapter 1 is visible), 6 = edge-case lesson, 7 = "Now let's see it live"

TELL IT AS A STORY (walk left to right, one sentence per chapter):
- "The Start button already exists in our app. Let me retell how a feature like this travels through BDD."
- 1 THE REQUEST: The Product Owner comes with a simple wish: press Start once, a recording begins, and it gets a unique ID.
- 2 THE CONVERSATION: Before anyone codes, PO, developer and tester talk for a few minutes. The tester asks the uncomfortable question: "What if someone presses Start twice?" The PO decides: keep the running recording, same ID, nothing new. That rule did not exist in the original request.
- 3 THE SCENARIOS: The team writes both examples down as Given-When-Then – that's our feature file. The PO can read and approve every word.
- 4 RED FIRST: We run the scenarios before writing any code. They fail – good, now "done" is clearly defined.
- 5 BUILD WITH TDD: The developer works in small Red-Green-Refactor steps: first the ID generator, then the Start logic. That's TDD working inside BDD.
- 6 ACCEPTED: All scenarios turn green. The PO reads the report in plain English and accepts the feature. From now on the scenarios run on every change.
- Point to the yellow box: the most valuable moment was chapter 2 – the edge case was found in a conversation, not reported by a frustrated user.

TRANSITION: "That's the story. Now let's see it live – chapters 3 to 6 in the real code." → switch to VS Code.

LIVE DEMO IN VS CODE – ⏱ 2:45 (4:45 – 7:30). Have the terminal and the app ready BEFORE the session (see README.md in bdd-vs-tdd-kt/).

0:00 – 0:45  THE SCENARIO AND THE STEP CODE – chapter 3 of the story
- Open demo/features/start_recording.feature – show both scenarios; the second one is the tester's question from the story.
  - GIVEN = initial state: the app runs and nothing is being recorded.
  - WHEN = the user action: press Start once.
  - THEN = the expected outcome: a recording starts, it gets a unique ID, and the ID belongs to that recording.
- Open demo/tests/bdd/test_start_recording.py: pytest-bdd links each sentence to a small Python function. scenarios() loads the feature file.
- The step functions are the only place where Python meets the plain-English scenario.

0:45 – 1:20  RUN IT (terminal in bdd-vs-tdd-kt/demo)
- Show the app in its initial state: "Idle – no recording active" (python -m recorder.gui).
- Run: pytest -v tests/bdd
- Point out that the test names ARE the scenario names: test_generate_recording_id_when_start_is_pressed – PASSED.

1:20 – 2:00  PRESS THE REAL BUTTON
- In the app window, press Start → status "Recording…" and an ID like REC-7E541CE09452 appears. Recordings created: 1.
- EDGE CASE: "Remember the tester's question – what if I press Start again?"
- Press Start again → same ID, still 1 recording. Exactly the second scenario.
- (If time) Run python report.py --open → chapter 6 of the story: the PO's view, green at unit level AND at GUI level.

2:00 – 2:45  WHAT THIS SHOWS
- tests/bdd is a simplified UNIT-LEVEL test (RecordingManager, no window). tests/gui is a REAL GUI test that clicks the actual Start button.
- Same scenario, different levels – BDD is not only for integration tests.
- The scenario checks WHAT happens, not HOW the code works inside.

FALLBACK (no GUI available): python -m recorder.simulate, type s, s, q. Say: "This is a simplified simulation of the button, not the real GUI."
-->

---
layout: default
---

<div class="kt-head">
  <h1>BDD, TDD and AI-assisted development</h1>
  <span class="kt-tag navy"><ph-sparkle /> Outlook</span>
</div>

<div class="kt-ai-cols">
  <div v-click class="kt-card kt-vibe">
    <h3><ph-warning-circle /> Vibe coding</h3>
    <div class="prompt">"Add a Start button that creates a recording ID."</div>
    <ul class="kt-dots">
      <li>The AI guesses everything we did not tell it</li>
      <li>Start pressed twice? → a <b>second recording</b> ✗</li>
      <li>The code looks convincing – nothing proves it is right</li>
    </ul>
  </div>
  <div class="kt-exact-steps">
    <div class="kt-label">Same feature, EXACT way – with what we already have</div>
    <div v-click class="step bdd"><span class="n">1</span><div><b>Give the AI our BDD scenarios</b><code>When the user presses Start again<br>Then the Recording ID should remain unchanged</code></div><em>Examples before code</em></div>
    <div v-click class="step tdd"><span class="n">2</span><div><b>One failing test at a time</b><code>test_each_recording_id_is_unique → RED</code></div><em>Tests as guidance</em></div>
    <div v-click class="step ai"><span class="n">3</span><div><b>The AI writes just enough code</b><code>new_recording_id(), press_start() → GREEN</code></div><em>AI does the typing</em></div>
    <div v-click class="step human"><span class="n">4</span><div><b>We review and refactor, then the next test</b><span>design, security, naming stay with us</span></div><em>Humans as a corrective</em></div>
  </div>
</div>

<!--
⏱ 0:45 (7:30 – 8:15)
CLICKS (5): 1 = vibe coding, 2–5 = EXACT steps one by one

SAY:
- A short outlook, because many of us now use AI assistants for coding. Question: does AI make BDD and TDD unnecessary? The opposite.
- codecentric calls this EXACT Coding: Example-guided (= our BDD scenarios), AI-Collaborative, Test-driven (= our TDD loop).
- LEFT (click): "vibe coding" – one vague prompt: "Add a Start button that creates a recording ID." The AI fills every gap with a guess. Pressing Start twice? It will probably just create a second recording – the exact bug our tester prevented in the story. And the code looks fine, so the review is superficial.
- RIGHT (clicks): the same Start button, the EXACT way – and we already have every piece:
  1. We give the AI our feature file. The scenarios tell it WHAT to build – including the edge case.
  2. We run ONE failing test, e.g. test_each_recording_id_is_unique. Red = a small, clear task. Small steps keep the AI's context focused.
  3. The AI writes just enough code to turn it green. That's where agents are strong.
  4. A human reviews and refactors: design, security, naming. Then the next test, until the list is done.
- Key message: the AI won't ask the tester's question. BDD makes sure someone asks it, TDD makes sure the answer is checked – every time the AI changes the code.
- Details: codecentric.de/en/knowledge-hub/blog/exact-coding-with-ai and their book "EXACT Coding".

TRANSITION: Let me wrap up.
-->

---
layout: default
variant: black
class: kt-navy
---

<h1 style="margin-bottom:18px">Summary &amp; Discussion</h1>

<div class="kt-summary">
<ul class="kt-checks">
<v-clicks>

  <li><ph-check-circle class="kt-tdd" /><span><b>TDD</b> helps ensure the <b>code works</b> as expected.</span></li>
  <li><ph-check-circle class="kt-bdd" /><span><b>BDD</b> helps ensure the <b>application behaves</b> as the business expects.</span></li>
  <li><ph-check-circle class="kt-bdd" /><span>BDD is <b>not</b> limited to integration or acceptance tests – it works at unit level too.</span></li>
  <li><ph-check-circle style="color:#fff" /><span>Both approaches <b>work best together</b>.</span></li>
  <li><ph-check-circle style="color:#a99bff" /><span>With <b>AI</b>, they matter even more – generated code still needs verification.</span></li>

</v-clicks>
</ul>
<div v-click class="kt-vs">
  <div class="bdd">
    <div class="big">BDD</div>
    <div class="q">What should the application do?</div>
    <div class="s">Are we building the right thing?</div>
  </div>
  <div class="tdd">
    <div class="big">TDD</div>
    <div class="q">How do we develop and verify it?</div>
    <div class="s">Are we building the thing right?</div>
  </div>
</div>
</div>

<!--
⏱ 1:00 (8:15 – 9:15), then about 45 seconds for answers (9:15 – 10:00)
CLICKS (6): 1–5 = summary points, 6 = BDD/TDD cards

SAY:
- To sum up in five points:
  - TDD helps us make sure our CODE works – Red, Green, Refactor.
  - BDD helps us make sure the APPLICATION behaves the way the business expects – Given, When, Then.
  - BDD is not only for integration or UI tests. We just ran the same scenario as a unit-level test and as a GUI test.
  - They work best together: BDD scenarios on the outside, TDD loops on the inside.
  - And with AI writing more of our code, these practices become more important, because generated code still needs to be verified.
- If you remember only one thing (point right): BDD = WHAT should the application do. TDD = HOW do we develop and verify it.

ASK THE TEAM:
- "Are we currently following BDD, TDD, both, or neither in our project?"
- Let people answer. Good follow-up questions:
  - "Which feature would be a good first candidate for a Given-When-Then scenario?"
  - "Who would like to pair on writing the first one?"
- Everything shown today (slides, feature file, tests and the demo app) is in the bdd-vs-tdd-kt/ folder of the presentation repo.
-->

---
layout: default
variant: black
class: kt-water
---

<div class="kt-thanks">
  <h1>Thank you!</h1>
</div>

<!--
⏱ Stays on screen during the team's answers and any questions (9:15 – 10:00).

SAY:
- "Thank you for listening!"
- Leave this slide up while people answer the discussion question or ask anything else.
- Remind everyone where to find the material: the bdd-vs-tdd-kt/ folder has the slides, the feature file, the tests and the demo app – try `python report.py` yourself.
- Optional close: "If you have a feature in mind for our first Given-When-Then scenario, come talk to me after the session."
-->
