# Two skills: fix-bug and proof-of-concept

## Objective

Add two skills that are useful in any project. `fix-bug` leads from a reported defect to a proven cause and, when asked, to a small fix with a test. `proof-of-concept` answers one open design question with a small, time-limited experiment that ends in a recommendation and not in production code.

## Out of Scope

- Scripts, templates and a register of defects with numbers. Both skills are one `SKILL.md`; a project that has its own place for such records keeps using it.
- Wissetty itself: nothing is built in, so its documentation and release notes do not change. `docs/customization.md` in the application only gives examples of these skills.
- The command `check`: it already covers what the quality check skill of the application repository adds for any project.

## Status

- Done: nothing yet
- Next: task 1
- Open questions: none

## Implementation Plan

- [ ] 1. Add `skills/fix-bug/SKILL.md` with the fields `name`, `description` and `license: Apache-2.0`, as in the other skills. Content:
  - Three levels, chosen from the request: record the report, analyse it, fix it. The agent does not go further than asked. A plain "fix this bug" covers all three without a stop in between, unless the options differ in behaviour, cost or risk in a way that the user has to decide.
  - Record: the words of the reporter unchanged, separate from the agent's interpretation. The report goes to the place the project uses, for example an issue, only when the user wants that; otherwise it stays in the answer. Secrets and personal data in the report are replaced by a marker before it is stored or posted anywhere.
  - Analyse: reproduce first and write down the steps. A bug that destroys or sends data is reproduced only on an isolated copy with disposable data; when that is not possible, say so and go on with the evidence there is. "Cannot be reproduced" is a result, with what was tried. Then the cause: own code, a dependency, the environment, or it works as specified. The commit that introduced it only when the available history shows it, as information and not as blame. Then one to three options with cost and risk; doing nothing or documenting a limit can be one.
  - Fix: a test that shows the reported symptom and is seen failing before the fix; when a test is not possible, say why and give the manual steps. Fix the cause, only for the reported defect. Other problems found on the way are listed, not fixed. Run the project's own checks. Do not weaken or skip tests.
  - End: what was wrong, what changed, how it was proven, what is left. Commit, push, merge and closing the report only when the user asks.
- [ ] 2. Add `skills/proof-of-concept/SKILL.md` with the same fields. Content:
  - Do not start one, and say why, when the question is already answered in the project, when a decision already settles it, when the answer would not change what gets built, or when it is only a difficult task.
  - Before any code, write a charter: the question in one sentence, the decision it serves, what counts as an answer, the options including the obvious one, the time limit as a point to stop, what will and will not be built, how the options are measured, the data. Show it to the user and wait for agreement, unless the user has already given these points or asked to go on without a stop.
  - Place: a separate worktree or a directory outside the project, never the user's working copy, so that the experiment does not mix with uncommitted changes. Its code is never merged. The charter and the report go where the project keeps such documents, or to `docs/poc/` with the date and topic in the file name when there is no such place, or to a place agreed with the user when the project cannot be written to. Commit only when the user asks or the project's rules say so.
  - Build only what the charter names; write an addition into the charter first. Tests, documentation and complete error handling may be left out. Rules about secrets, personal data, licences and systems of other people still apply, and no production data or paid services without permission.
  - Measure all options with the same data under the same conditions and note them. Stop at the time limit and report what is known; "still open" is a valid result. Stop earlier when the question is answered.
  - Report: question and answer, what was built and left out, measurements, cost and benefit of each option, surprises, limits, one recommendation with its reason, the next step for each possible decision.
  - The user decides. The code of the experiment does not go into the product. Remove the worktree or directory only after the decision, when the user agrees, the charter and the report are saved in their place outside it, and nothing else in it is still needed.
- [ ] 3. In `README.md`, add both skills to the table, with "nothing" in the column `Needs`, and change the sentence about the licence: it says "The four skills are based on ForgeCode" and has to name the ones in `NOTICE` instead. `NOTICE` names its four skills one by one and stays as it is.
- [ ] 4. Check the result: `scripts/check.py`, installation with `npx skills` for all projects (`-g`) from the local directory with an empty temporary home directory, and `wissetty list skill` with a debug binary, the same home directory and an empty project. Remove this plan in the last commit.

## Verification Criteria

- `python3 scripts/check.py` ends with 0, and with a wrong `name` in either new file it ends with 1.
- `npx skills add <local directory> -g` offers and installs six skills.
- `wissetty list skill` shows both with their descriptions, and no built-in skill has one of these names.
- The texts name no project, tool or path that exists only in one repository.
- How well a real model follows the skills is not tested; the pull request says so.

## Decisions

- One skill for the whole experiment instead of one for the charter and one for the run: the second is useless without the first, and a single file keeps the rules together.
- The name `fix-bug`, because `fix` is too general to be chosen by its description.
- The texts are written from scratch.

## Potential Risks and Mitigations

1. **`fix-bug` makes a trivial correction slow**
   Mitigation: the description limits it to reported defects in behaviour and leaves out typing errors and lint messages.
2. **`fix-bug` and `resolve-fixme` are confused**
   Mitigation: each description says what it is for: a reported defect, or `FIXME` comments in the code.
