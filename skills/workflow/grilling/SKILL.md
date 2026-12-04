---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet.

## Asking a round

Ask every round with the **AskUserQuestion** tool, never as questions in plain text.
Ask the whole frontier in one round. The tool takes at most 4 questions per call, so
split a bigger frontier into batches of up to 4 and make the calls back to back, most
fundamental questions (the ones most other decisions hang off) first. Don't recompute
the frontier between batches of the same round; questions within a round are
independent by definition.

For each question:
- **question**: one clear sentence ending in "?". It must stand on its own: the user may
  only see the dialog, so include any context or finding it depends on, briefly.
- **header**: a short label, max 12 characters (e.g. "Storage", "Auth", "Scope").
- **options**: 2-4 distinct choices. Put your recommended answer first and end its label
  with " (Recommended)". Use each option's description for the trade-off in one sentence.
  Don't add an "Other" option: the tool adds one automatically for free-text answers.
- Open-ended question? Still offer 2-4 concrete candidate answers; the user can pick
  "Other" to write their own.
- **multiSelect**: true only when several options can sensibly apply together.
- **preview**: only when comparing concrete artifacts (a layout, a code shape, a config).

Before the first batch, write at most one or two short lines saying what this round
covers. Write nothing between batches. After the last batch's answers come back, briefly state what's now settled (one line per decision),
then recompute the frontier and ask the next round.

If the user picks "Other" or adds notes, treat that as their decision; follow up in the
next round only if it opens new branches.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
