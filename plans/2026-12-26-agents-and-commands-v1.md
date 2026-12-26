# Add agents and commands to the shared repository

## Objective

This repository offers only skills. After this change it is called `wissetty-extras` and also has two agents and three commands for Wissetty, with a check that keeps the files valid and a README that says how to install each kind. The maintainer chose the name and the contents.

## Out of Scope

- An install command in Wissetty (`wissetty add …`): decided after its first release.
- Making the repository public. That happens together with the application repository.
- Starting Wissetty in the check: there is no public release to download yet. The files are tried by hand, see task 5.
- Changes to the four existing skills.
- The link in the application's documentation and a sentence in its README: a separate pull request in that repository, after this one is merged.

## Status

- Done: nothing yet
- Next: task 1
- Open questions: none

## Implementation Plan

- [ ] 1. `agents/reviewer.md`: reviews changes and reports problems by severity with file and line. Tools `search` and `read` only, so it cannot change files, run commands or call other agents. It gets a diff as a file path or in the message, reads the surrounding code, reports only problems it checked, and says what it did not check. No `provider` or `model`, so the user's default applies.
- [ ] 2. `agents/test-writer.md`: writes tests in the style of the project and runs them. Tools: `search`, `read`, `write`, `patch`, `multi_patch`, `shell`. It does not change the code under test; if a test shows a fault there, it reports the fault. Known limit: `write` and `shell` cannot be restricted to test files, so this is an instruction and not a boundary; the README says so.
- [ ] 3. Commands. Text after the name is appended by Wissetty unless the prompt uses `{{parameters}}`.
  - `commands/check.md`: finds the project's own formatter, linter and tests (`AGENTS.md`, contribution guide, build files, CI), runs them, fixes what they report and runs them again. It does not weaken tests or rules to make them pass, and does not commit.
  - `commands/review.md`: reviews the changes named in the parameters, otherwise the uncommitted ones including new files, otherwise the branch against the default branch. If the active agent cannot run Git, as `sage`, it reviews a diff that the user gave, or else says to switch to `wissetty` and stops. If it can delegate and `reviewer` is installed, it writes the diff to a temporary file outside the project, gives `reviewer` the absolute path, because `reviewer` cannot run Git, and removes the file afterwards. Otherwise, for example with `subagents = false`, it reviews the diff itself. It changes nothing in the project.
  - `commands/fixme.md`: uses the skill `resolve-fixme`. A path selects the `FIXME` comments to work on; the work itself may need changes in other files, and the prompt says so. If the skill is missing, it says how to install it and stops.
- [ ] 4. Check: `scripts/check.py` with PyYAML, and `.github/workflows/check.yml`, which runs it for pull requests and `main` with read-only permissions, actions pinned to a commit and PyYAML pinned to a version. It reports every problem with its file and fails if
  - front matter is missing, is not valid YAML or has the same field twice, which PyYAML accepts and Wissetty does not; `id`, `title` and `description` (agents) or `name` and `description` (commands, skills) are not non-empty strings; `tools` of an agent is not a non-empty list of strings; or an agent or command has another field, because the check does not know its type. A new field is added to the check first;
  - `id` or `name` differs from the file name, or for skills from the directory name;
  - an agent lists a tool that is not in the list of tool names in Wissetty's `docs/customization.md`, which includes `search`;
  - an agent, command or skill is not linked in the README, or the README links to a missing file.
  - Proof: run it on the repository, and on copies with one fault each: missing field, a list as `title`, an extra field, `title` twice, broken YAML, wrong name, unknown tool, missing README entry, dead link.
- [ ] 5. Try the files with a debug build of Wissetty in a temporary home, with a local fake model and no login: both agents and all three commands are listed without a warning. `list tool reviewer` enables only reading and searching. The prompt that the fake model receives from `cmd execute` is complete for each command, with and without text after the name.
- [ ] 6. README, `NOTICE`: new title and addresses, a table for each kind, and what an entry needs. `npx skills add` installs skills only. Agents and commands are copied with `cp -i`, which asks before it replaces a file, to `.wissetty/agents` and `.wissetty/commands` in a project, or to `agents` and `commands` in the data directory (usually `~/.wissetty`; link to the page that says how to find it). `NOTICE` keeps the attribution of the four skills to ForgeCode.
  - Proof: run the copy commands in a temporary home and start task 5 from their result. Install the skills there with `npx skills add <local directory> -g`; `wissetty list skill --custom` shows exactly the four.
- [ ] 7. Before the pull request is opened, rename the repository on GitHub and update its description. GitHub redirects the old address, so the link in the application keeps working until it is changed.
  - Proof: `git ls-remote` works with the old and the new address.

## Verification Criteria

- The check passes on the repository and fails on each of the faulty copies.
- Wissetty lists the two agents and three commands from files that were copied as the README says, without a warning.
- `reviewer` has no tool that changes files, runs commands or calls other agents.
- The workflow passes on GitHub.

## Decisions

- Three commands and two agents are enough to start. More follow when somebody needs them.
- `review` works without `reviewer`, because agents and commands are installed one by one.

## Potential Risks and Mitigations

1. **The list of tool names in the check becomes outdated**
   Mitigation: it fails visibly on a new name, and adding the name is one line.
2. **Somebody uses the old name for a new repository, which ends the redirect**
   Mitigation: only members of the organisation can create it; the application's link is changed right after the merge.
