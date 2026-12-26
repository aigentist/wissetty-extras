---
name: check
description: Run the project's own formatter, linter and tests, and fix what they report
---

Check whether the current state of this project is ready to be committed, and fix what is not.

1. Find the project's own commands for formatting, linting, type checks and tests. Look in `AGENTS.md`, the contribution guide, the README, the build files and the CI configuration. Use these commands and do not install other tools. If a kind of check does not exist here, leave it out and say so.
2. Note which files are already changed, so that you can tell your changes from the ones that were there before.
3. Run the formatter, then the linter and the type checks, then the tests. If the tests take long, start with the ones that cover the changed files.
4. Fix the cause of every problem they report. Do not make a check pass by removing or skipping tests, by changing an expected result without a reason in the code, or by switching off rules. If a problem can only be solved that way, or needs a decision, leave it and report it.
5. Run the checks that failed again, and at the end all of them once more, until they pass or only problems are left that you report.

Do not commit, and do not run commands that publish or deploy something.

At the end say which commands you ran and their results, what you changed and why, and what still fails.
