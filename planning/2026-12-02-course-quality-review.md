# Review: making the course itself good

Date: 2026-12-02 · Status: proposal, nothing implemented

One lesson exists. Everything else built so far is scaffolding, and scaffolding
is easy to admire while the teaching stays mediocre. This is a review of the
teaching, with the changes worth making before lesson 01 rather than after
lesson 20, when the template is expensive to change.

## What is already right

Worth naming, so it does not get redesigned away.

- **Common mistakes in every lesson.** Error messages are what beginners
  actually search for and what stops them. Most courses omit them.
- **Examples that run on the page**, broken ones included. A reader can watch
  `IndentationError` happen instead of being told about it.
- **Output is tested.** The `# ->` comments cannot quietly become wrong.
- **My notes.** Writing down what confused you is metacognition, and it is the
  part a polished textbook cannot have.
- **One lesson at a time, as it is learned.** Slower, more honest, and the
  notes stay real.

## What is missing

In the order I would fix it.

### 1. Nothing asks the reader to predict before they run

A reader scrolls, sees `print("Hello, world!")`, sees `# -> Hello, world!`
beside it, and learns almost nothing. The comment answers the question before
it is asked.

PRIMM (Predict, Run, Investigate, Modify, Make) puts prediction first. In a
study across 13 schools and 493 students aged 11 to 14, classes taught with
PRIMM outscored the control group on the post-test. The reasoning is that
novices are asked to write programs long before they can read one, so reading
and predicting comes first. The evidence base is small and mostly from the
original authors, but the Predict step costs nothing and this site already has
the Run button that makes it work.

**Change:** in each lesson, one or two examples become *predict first*. The
expected output moves out of the comment and into a collapsed block, so the
reader commits to an answer, presses Run, and compares.

The tests need a small extension: an example without a `# ->` comment is
currently skipped by the output check. A hidden expected-output block should be
checked the same way, so a predict example is as trustworthy as any other.

### 2. Every exercise is "write this from scratch"

Lesson 00's five exercises are all the same shape. That is the hardest shape,
and the research says it is not the only one worth setting.

Parsons problems give the learner the correct lines, scrambled, to put in
order. Studies find learning gains comparable to writing code, with lower
cognitive load, and students with low confidence do measurably better with one
as scaffolding. Faded Parsons problems transfer to code writing about as well
as writing code does, and students prefer them.

**Change:** a standard mix per lesson, roughly:

1. **Predict.** What does this print? (recall, no typing)
2. **Fix.** Here is code with one of this lesson's mistakes in it.
3. **Order.** Scrambled lines to arrange, with the solution collapsed.
4. **Write.** The classic.
5. **Extend.** Take the worked example somewhere new.

A Parsons problem needs no JavaScript. A list of scrambled lines in a code
block and a collapsible answer works on the site and on GitHub.

### 3. Nothing comes back

Lesson 07 never mentions lesson 03 again. Retrieval practice and spacing are
the two best-evidenced findings in learning science, and both need earlier
material to reappear.

**Change:** every lesson opens with **Warm-up**: two or three one-line
questions drawn from earlier lessons, answers collapsed. Lesson 01's warm-up
points back at lesson 00, and by lesson 10 the questions are sampling from
across the stage. It costs three lines per lesson to write.

### 4. The mental model is left implicit

The misconception research is blunt about where beginners break. Assignment is
read as symmetric, so `x = 2` and `2 = x` feel interchangeable, and students
apply a substitution model from mathematics. Misconceptions about variables
have barely changed in thirty years of studies. One K-12 study found that
spending longer on variables and sequencing measurably reduced them, and
recommended teaching the semantics rather than the syntax.

**Change:** on the lessons where memory is the hard part (variables, lists,
mutability, functions, scope), add a **See it step by step** link to
[Python Tutor](https://pythontutor.com/) with the example pre-loaded, so the
reader watches names point at values. The URL takes the code in its fragment,
so the link is just a URL and costs nothing to host.

Lesson 01 should also be longer than instinct suggests. It is the single most
misconception-prone topic in the course.

### 5. Terms are defined twice, and linked nowhere

The glossary has 37 entries. No lesson links to it. First use of a term in a
lesson should link to its entry, so the glossary becomes the thing a reader
falls back to instead of a page nobody visits.

### 6. A reader cannot tell what they have finished

The roadmap tracks what *is written*, not what the reader has *read*. A
"mark as done" checkbox per lesson, stored in the browser, turns the stage
pages into a progress board. Small feature, and the kind of thing that makes
people come back.

### 7. Exercises give the reader no feedback

The repository checks the solutions. A reader editing an example in the
browser gets nothing. Since Pyodide is already loaded, a **Check** button could
run hidden assertions against what they wrote and say which one failed. This is
the most expensive item here and the only one I would not do before lesson 05.

## Proposed lesson shape

The eight headings stay. Two additions, one change:

```text
# NN · Title
> In one sentence

## Warm-up            ← new: 2-3 recalls from earlier lessons, answers hidden
## What & why         ← add a Python Tutor link where memory is the point
## Syntax
## Worked examples    ← at least one is predict-first
## Common mistakes    ← ground these in documented misconceptions
## Exercises          ← the five shapes above, not five write-from-scratch
## My notes
## Recap
## Next
```

Warm-up goes before *What & why* so retrieval happens before new material.
The structure test and the template both need updating, and lesson 00 needs a
warm-up section added (it has nothing to recall, so it gets a short "what you
should be able to do before starting" instead).

## What I would not do

- **No videos.** They date badly and cannot be tested.
- **No gamification beyond the progress checkbox.** Points and streaks suit
  apps with daily users, not a reference someone returns to twice a year.
- **No quizzes with scores.** The predict steps already do retrieval, without
  pretending to assess anyone.
- **Do not widen the roadmap.** Thirty-three lessons is already a lot of
  writing. Depth on variables beats a thirty-fourth lesson.

## Order of work

1. Template and structure test changes (warm-up, exercise shapes).
2. Predict-first support in the output test.
3. Lesson 01, written to the new shape, deliberately slower than feels
   necessary.
4. Glossary links, as lessons land.
5. Progress checkboxes.
6. Check buttons on exercises, once there are enough exercises to justify it.

## Sources

- Sentance, Waite and Kallia (2019), *Teaching computer programming with
  PRIMM: a sociocultural perspective*, Computer Science Education.
- Systematic reviews and classroom studies of Parsons problems, including
  faded Parsons problems and their effect on code-writing transfer.
- Kohn (ETH Zurich), on the symmetric-assignment misconception, and K-12
  misconception studies on variables and sequencing.
