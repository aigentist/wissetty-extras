---
name: fix-bug
description: Handle a reported bug from the report to a proven fix. Records what was reported, reproduces the bug, finds its cause, weighs the options and fixes it with a test that failed before. Use when the user reports a bug or a regression, or asks to record, investigate, find the cause of, or fix one.
license: Apache-2.0
---

# Fix a Bug

## Decide how far to go

There are three levels. Take the level from the request and do not go further than asked.

| The user wants | Do |
| --- | --- |
| to note a bug | Record |
| to know why it happens, or what can be done | Record, Analyse |
| the bug fixed | Record, Analyse, Fix |

"Fix this bug" covers all three without a stop in between. Stop and ask only when the possible fixes differ in behaviour, cost or risk in a way that the user has to decide.

## 1. Record

Write down:

- **Reported**: the words of the reporter, unchanged. Replace passwords, tokens, keys and personal data with a marker such as `[removed]` before you store or post them anywhere.
- **Understood**: your interpretation, separate from the report. What was expected, what happened instead, where, since when, in which version and environment.
- **Unknown**: what the report leaves open. Ask only for what you cannot find out yourself and need in order to go on.

Keep the record in your answer. Put it where the project tracks bugs, for example in an issue, only when the user wants that. Look for an existing report of the same bug first.

## 2. Analyse

### Reproduce it

Reproduce the bug before you look for the cause, and write down the exact steps and the result.

- If the bug destroys data or sends it somewhere, reproduce it only on an isolated copy with data that can be lost. If that is not possible, say so and go on with the evidence there is, such as logs and code.
- "Cannot be reproduced" is a valid result. Say what you tried, in which environment, and what information would help. Do not invent a cause to have something to fix.

### Find the cause

Follow the symptom back to the place where the behaviour first goes wrong. Check each assumption by running or reading something, and say which parts are proven and which are likely.

Say what kind of cause it is:

- the project's own code
- a dependency
- the environment or the configuration
- no defect: it works as specified, and the expectation or the documentation is wrong

Give the file and line when you know them. Name the change that introduced the bug only when the available history shows it. It helps to understand the intent of the code; it is not there to blame anyone.

Look for other places with the same mistake and list them.

### Weigh the options

Give one to three options, each with what it changes, its cost and its risk, and recommend one. Doing nothing, or documenting a limit, can be an option. Do not add options only to fill the list.

## 3. Fix

1. **Write a test that shows the reported symptom.** Run it and see it fail for the expected reason before you change the code. If a test is not possible, say why and write down the manual steps that show the bug.
2. **Fix the cause**, not only the place where the symptom shows. Change what this defect needs and nothing else.
3. **Run the test again** and see it pass, then repeat the steps from the reproduction.
4. **Run the project's own checks.** Look for the commands in `AGENTS.md`, `CONTRIBUTING.md`, the README or the CI configuration.

Rules:

- Do not weaken, skip or delete a test, and do not change an expected result to match the output, unless the expectation itself is the bug. If it is, say so.
- List other problems you find on the way. Do not fix them in the same change.
- If the fix does not work, undo it before you try the next one, so that no leftovers stay behind. Undo only your own changes.
- If the cause turns out to be a different one, go back to the analysis and tell the user.

## Report

End with a short summary:

- what was wrong and why
- what you changed, or what you recommend
- how it was proven: the test that failed before and passes now, or the manual steps
- what is left: checks you could not run, other places, other problems

Commit, push, merge, or comment on and close the report only when the user asks for it.
