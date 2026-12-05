<!-- description: The exact message, then what it means and the fix. Keep it
under 160 characters and lead with the message a reader pasted into a search. -->

# ExactError in Python

<!--
How to use this template:
1. Copy it to docs/errors/<slug>.md and add it to `nav` in mkdocs.yml.
2. Add a row to docs/errors/index.md.
3. Replace every comment with real content and delete the comments.

The H1 is the error as a reader would recognise it, in plain text. No inline
code in a heading: the highlighter wraps it in a span the table of contents
drops, which corrupts the page title and the nav label.
-->

<!--
One or two sentences on what the error means, then, if the error has several
wordings, a bullet list linking to the section for each one. A reader arrives
here having pasted a message, so the first screen has to show them theirs.
-->

## `the exact message`

<!--
The smallest code that produces it. Fenced {.python notest} because it is
meant to fail, with the real output in a text block underneath. The error
test runs this and compares, so the message has to be what Python prints.

Where the wording differs between 3.12 and 3.14, quote only the part they
share and say on the page why it stops there. CI runs both.
-->

```{.python notest}
broken = example()
```

```text
ExactError: the exact message
```

**What happened.** <!-- The cause, in plain words. Not a restatement. -->

**The fix.** <!-- What to change. Follow it with the corrected code as a
runnable ```python block with a `# ->` comment, so the reader can press Run
and see it work. The fix is the one place proof is worth most. -->

```python
fixed = example()  # -> works
```

## Related

<!-- Links to the other error pages a reader who got this one might want. -->

**Covered in** <!-- [NN · Lesson](../01-beginner/NN-slug.md#anchor), the lesson
that actually teaches this, not merely the first one that happens to show it. -->
