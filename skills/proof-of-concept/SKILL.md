---
name: proof-of-concept
description: Plan, run and report a time-limited proof of concept (PoC, spike, experiment) that answers one question before a decision. Writes a short charter first, builds only what the question needs, measures the options under the same conditions and ends with a recommendation. Use when the user wants to try out, compare or prove the feasibility of a technology or an approach, or to run or finish a PoC that was already started.
license: Apache-2.0
---

# Proof of Concept

A proof of concept buys an answer, not a first version of the product. Its result is a report that makes a decision possible. The code is thrown away.

## 1. Check that it is needed

Do not start one when:

- the project already has the answer in its documents, code or earlier experiments
- a decision already settles the question, and nothing has changed since
- the answer would not change what gets built
- it is only a difficult task, and nothing about it is uncertain

Say which of these applies, point to the place that shows it, and suggest what to do instead.

If a charter already exists, read it and go on from where the work stopped.

## 2. Write the charter

Write it before any code. One page is enough:

- **Question**: one sentence. Two questions are two experiments, or one of them can wait.
- **Decision**: what depends on the answer, and who decides.
- **Answer**: what counts as "yes" and as "no", with numbers where possible. Fix this now, so that the result cannot move the goal.
- **Options**: what is compared, including the obvious one, such as keeping what is there.
- **Time limit**: the point at which work stops, with or without an answer.
- **Scope**: what will be built and what will not.
- **Measurement**: what is measured, how, and with which data.

Show it to the user and wait for agreement. Go on without waiting only when the user has already given these points or asked you not to stop.

## 3. Choose the place

- **Code**: a separate worktree, or a directory outside the project. Never the working copy of the user, because the experiment would mix with uncommitted changes. The code is never merged.
- **Charter and report**: where the project keeps such documents. If it has no such place, use `docs/poc/`, with the date and the topic in the file name. If the project cannot be written to, agree on another place with the user, outside the experiment.

Commit only when the user asks for it or the rules of the project say so.

## 4. Build and measure

- Build only what the charter names. If something more is needed, write it into the charter first, with the reason.
- Start with the part that is most likely to fail.
- Tests, documentation and complete error handling may be left out.
- These rules still apply: no secrets in code or notes, care with personal data, the licences of what you use, and respect for systems of other people. Use production data or paid services only with permission.
- Measure every option with the same data under the same conditions, and note them: versions, machine, settings, number of runs. Write results down as you get them, also the ones that do not fit.

Stop when the question is answered, even if time is left. Stop at the time limit, even if it is not answered: "still open" is a valid result. Do not extend the limit yourself; the user can.

## 5. Report

- **Question and answer**: yes, no or still open, in the first lines, measured against what the charter defined
- **Built and left out**
- **Measurements**: the numbers and the conditions, so that someone else can repeat them
- **Options**: cost and benefit of each
- **Surprises**
- **Limits**: what the experiment does not show, for example behaviour under real load
- **Recommendation**: one, with its reason
- **Next step**: for each decision that is possible

Keep what was measured apart from what you assume. A failed experiment that answers the question is a success; report it the same way.

## 6. After the decision

The user decides, not the report. The code of the experiment does not go into the product: building the chosen option is a separate task.

Remove the worktree or the directory only when all of this is true:

- the decision is made
- the user agrees to the removal
- the charter and the report are saved outside of it
- nothing else in it is still needed
