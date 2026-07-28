# Marketability

Acceptance is not the end state. A paper that is accepted and never read changed
nothing. This file is about the difference between a paper that circulates and one
that sits in the proceedings, and about doing that honestly.

**The line.** Marketability here means *findable, memorable, and easy to explain
correctly*. It never means overclaiming, hype, or a title the evidence does not
support. Every technique below has to survive the claim-evidence matrix
([`evidence.md`](evidence.md)) unchanged. A paper that oversells gets cited once,
in a rebuttal to it.

## Why it matters before acceptance too

Reviewers bid on papers by title and abstract. Area chairs assign by the same. A
paper whose first sentence does not say what it is competes for attention with a
hundred others, gets the least enthusiastic bidder, and is read at 1 a.m. The work
that makes a paper legible to a reader is the same work that makes it legible to a
tired reviewer.

## The name

A method with a name is a method people can talk about. A method without one is
"the approach from that paper".

- **Pronounceable, short, and spellable from hearing it.** If it cannot be said in a
  hallway, it will not be said.
- **Not already taken** in your subfield or an adjacent one. Search before you
  commit; a collision costs you every search result.
- **Not a forced backronym.** `SPARKLE (Sparse Parallel Adaptive Routing for
  Knowledge-Level Extraction)` is a tell that the name came before the idea.
- **Searchable.** A common English word alone is unfindable; pair it with the domain
  or make it distinctive.
- **Names the mechanism when you can.** A name that hints at what it does teaches
  the reader twice.

Not everything needs a name. Name a method, a benchmark, or a dataset. Do not name
an observation, a training trick, or a single hyperparameter setting; it reads as
overselling a small thing.

## The title

The title is read a thousand times more often than the paper. See
[`architecture.md`](architecture.md) for the patterns; the marketability angle:

- **Front-load the searchable words.** Readers scan the first four or five.
- **State the finding when the finding is the contribution.** "Attention heads
  specialize by position, not by content" travels further than "An analysis of
  attention head behavior".
- **Avoid the colon-subtitle reflex** unless the first half is a name worth
  establishing.
- **Do not promise scope you did not evaluate.** A title that says "for language
  models" when you tested one 7B model is the kind of thing a reviewer opens with.
- **Test it out loud.** If a colleague cannot repeat the title after hearing it
  once, shorten it.

## The one-sentence pitch

Write the sentence you would say if someone asked what the paper does, in a
corridor, with ten seconds. It should contain the mechanism and the consequence.

> Gating memory updates on a verifier instead of on retrieval score keeps
> long-context accuracy flat where retrieval-augmented models fall off after 32k.

This sentence does a lot of work: it is the abstract's second sentence, the
introduction's third paragraph, the talk's opening, and the thing a reader repeats
to someone else. If you cannot write it, the contribution is not sharp yet, which
is a Phase 1 problem rather than a marketing one.

## The abstract's first sentence

Most readers decide from it. Three that work:

- **The finding**: "Retrieval-augmented models lose accuracy past 32k tokens because
  recall degrades faster than the model's ability to use what it retrieves."
- **The tension**: "Longer context windows have not translated into better
  long-context reasoning."
- **The object**: "We release a benchmark of 4,300 multi-document questions with
  verified answer provenance."

One that does not: "In recent years, large language models have shown remarkable
capabilities across a wide variety of tasks." It says nothing, and it is the
sentence a skimming reviewer uses to decide the paper is generic.

## Figure 1 as the shareable object

Figure 1 is what gets screenshotted, put on a slide by someone else, and posted.
That makes it the highest-leverage object in the paper.

- It should be understandable **without the caption**, by someone who has not read
  the paper.
- It should carry the paper's claim, not the system's architecture, unless the
  architecture *is* the claim.
- It should be legible at thumbnail size, because that is how it will first be seen.
- Put the method name in it, so a screenshot carries attribution.

See [`diagrams.md`](diagrams.md) for how to build it.

## Findability

- **Keywords that match how people search**, not how you think about it. If the
  field says "long-context", do not only write "extended sequence".
- **The abstract carries the searchable terms**, because abstract text is what
  search indexes and what reviewers bid on.
- **Consistent naming across the paper, the repository, the arXiv listing, and any
  post.** One name, spelled one way.
- **Release the artifact with the same name**, and put the paper link in its README.
- **The arXiv primary category decides your readership.** See
  [`lifecycle.md`](lifecycle.md).

## Explaining it afterward

- **A thread or blog post** is one claim, one figure, one number, one limitation,
  and a link. The limitation is what makes people trust the rest.
- **The talk** is the pitch sentence, the failure that motivated it, the mechanism,
  one result, and one honest limit. Not the paper read aloud.
- **The poster** is one figure, one claim, and a reason to stop walking. Not the
  paper shrunk.
- **A short demo or notebook** does more for adoption than an extra ablation.

## What breaks trust

These buy attention now and cost credibility permanently. None is worth it.

- A title or abstract claim the experiments do not support.
- "State of the art" without naming the benchmark, the setting, and the date.
- A cherry-picked qualitative figure with no failure cases.
- A name for a trivial variation.
- Hiding a limitation that a reader will discover in ten minutes with the code.
- A press release ahead of peer review, framed as more certain than the paper.

The check: would you be comfortable if the most skeptical person in your subfield
read the paper and the post side by side? If not, fix the post, not the paper.
