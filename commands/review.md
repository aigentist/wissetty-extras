---
name: review
description: Review the uncommitted changes, the current branch or the changes you name, without changing the project
---

Review code changes and report the problems you find. Do not change anything in the project: no edits, no commits, no switching of branches.

{{#if parameters}}Review this: {{parameters}}

{{/if}}## 1. Find the changes

If you cannot run Git with your tools, review a diff that the user gave you in this conversation. If there is none, say that this command needs an agent that can run commands, such as `wissetty`, and stop.

Otherwise use the first of these that applies:

1. The changes that the user names above, for example a commit, a branch, files or a pull request. If text above only says what to look for, choose the changes with the next two points.
2. The uncommitted changes, staged and not staged, together with new files that Git does not track yet and does not ignore. `git diff HEAD` does not show these new files, so list them with `git ls-files --others --exclude-standard`.
3. The commits of the current branch since it left the default branch, for example `git diff origin/main...HEAD`. Find out the name of the default branch first.

If there are no changes, say so and stop.

## 2. Review them

If you can delegate work to other agents and one of them has the ID `reviewer`, let it do the review:

1. `reviewer` cannot run Git. Write the diff to a new temporary file outside the project, for example one that `mktemp` creates.
2. Give `reviewer` the absolute path of that file, the absolute path of the project, the absolute paths of new files that are not in the diff, what the change is meant to do, and what the user asked to look for.
3. Remove the temporary file afterwards, also if the review failed.
4. Check the problems it reports against the code, and leave out those that are wrong.

Otherwise review the changes yourself. Read the code around each change and the places that use it, not only the diff. Look for wrong behaviour, cases that are not handled, hidden errors, security problems, lost data, and tests or documentation that no longer match. Report only problems for which you can name the input or state that causes them. Leave out matters of taste.

## 3. Report

Say which changes you reviewed. List the problems, the most severe first, each with file and line, what goes wrong and when, and a suggestion for a fix. Say what you did not check. If you found no problems, say so.
