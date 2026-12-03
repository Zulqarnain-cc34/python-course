# The Stage 1 capstone, and why it waits for lesson 07

Date: 2026-12-03 · Status: specified, blocked on lesson 07

Stage 1 ends with a project. `docs/projects/index.md` has promised one since
the repo was set up, the template is written, and the structure test is
already waiting for the page. This settles what it builds and why it is not
being written today.

## The blocker, which the renumber created

The projects index says the Stage 1 project combines "input, conditionals,
loops, lists". That was written when functions were lesson 11, after every
data-structure lesson, so a Stage 1 project genuinely could not use one.

Functions are lesson 07 now. A reader arriving at the capstone after lesson
10 has had them for three lessons. A capstone written without them would be
one long `while` loop with a stack of `elif` branches, teaching a shape the
course has already taught them to avoid, at exactly the moment it claims to
pull the stage together.

Lesson 07 is not written. So the page waits for it, and the index row needs
its concepts updated when it lands.

## What it builds

A to-do list at the command line, rather than the number-guessing game the
index offers as an alternative.

The guessing game is a loop, a comparison and a counter. It exercises two
lessons well and the rest not at all. The to-do list needs a collection that
changes (lists), a record with fields that travel together (tuples), a
lookup that is not by position (dictionaries), a menu (conditionals), a main
loop, and text formatting on the way out. That is the whole stage, which is
what a capstone is for.

## The sample run the Goal section opens with

    $ python todo.py
    1 add  2 list  3 done  4 quit
    > 1
    What needs doing? buy milk
    Added.

    > 1
    What needs doing? call the bank
    Added.

    > 2
    1. [ ] buy milk
    2. [ ] call the bank

    > 3
    Which number? 1
    Marked done.

    > 2
    1. [x] buy milk
    2. [ ] call the bank

    > 4
    2 tasks, 1 done.

## Concepts used, and the lesson each comes from

| From | What the project uses it for |
| --- | --- |
| 01 · Variables | the running list, the menu choice |
| 02 · Numbers | turning a typed choice into a number |
| 03 · Strings | the `[x]` marker and the closing tally |
| 04 · Input & output | the prompt loop and every line it prints |
| 05 · Conditionals | the menu, and rejecting a number nobody typed |
| 06 · Loops | walking the list to print it |
| 07 · Functions | one per menu action, which is the point |
| 08 · Lists | the tasks themselves, added to and changed |
| 09 · Tuples | returning the task and its state together |
| 10 · Dictionaries | counting done against outstanding for the tally |

Nothing from lesson 11 onwards. No files, no exceptions, no classes: the
list lives in memory and the program forgets it on exit, which is the honest
limit of Stage 1 and the first thing the Stage 2 project fixes.

## The five sections, and what goes in each

**Goal.** The sample run above, and one paragraph on what it does.

**Concepts used.** The table above, each row linking to its lesson.

**Plan.** How it was broken down *before* any code: the four actions, the
decision to keep each task as a `(text, done)` pair, and the loop that reads
a choice and dispatches on it. This section is the one a reader learns most
from, because it is the part they cannot see in finished code.

**Code walkthrough.** Each function shown and explained in the order it was
written, not the order it appears in the file. The interesting moments are
unpacking a pair in the print loop, why marking done replaces the pair
rather than editing it, and why the menu validates its input before using it.

**Try extending it.** Five, easy to harder: a priority flag, deleting a
task, sorting done ones to the bottom, editing a task's text, and keeping
the list between runs, which is deliberately out of reach until Stage 2.

## Where it sits

- Page at `docs/projects/01-todo-list.md`, added to `nav` under Projects.
- Code at `projects/01_todo_list/todo.py`, which the suite already collects,
  so its printed output is checked the same way a lesson's is.
- The Stage 1 row in `docs/projects/index.md` changes from "Planned" to
  written, and its concepts column gains functions and dictionaries.
- The page has to pass the five project headings the structure test
  enforces. That test currently skips, because no project page exists; this
  is the page that turns it on.

## What has to happen first

Lesson 07. Once it exists, this page is a morning's writing against the
spec above, and the only open question is whether the walkthrough shows the
whole file at the end or leaves it to the repository.
