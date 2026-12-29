# Wissetty extras

Agents, commands and skills for [Wissetty](https://github.com/aigentist/wissetty) that are useful in any project. They are Markdown files: read them, copy the ones you want and change them as you like. There are also guides for using [external tools](#integrations) with Wissetty.

## Agents

An agent has its own instructions and its own tools. Use one with `wissetty --agent reviewer`, or let the `wissetty` agent hand it a part of the work.

| Agent | What it does | Changes files |
| --- | --- | --- |
| [`reviewer`](agents/reviewer.md) | Reviews changes and reports problems by severity, with file and line | no, it can only search and read |
| [`test-writer`](agents/test-writer.md) | Writes tests in the style of the project and runs them | tests only, see below |

`reviewer` cannot run Git, so it needs a diff. The command `review` takes care of that.

`test-writer` is told not to change the code under test. This is an instruction and not a boundary: its tools can write any file and run any command.

## Commands

A command is a saved prompt. Type `/review` in the interactive mode, `:review` in ZSH, or run `wissetty cmd execute review`.

| Command | What it does | Text after the name |
| --- | --- | --- |
| [`check`](commands/check.md) | Runs the project's own formatter, linter and tests, and fixes what they report | what to limit it to, for example `only the docs` |
| [`review`](commands/review.md) | Reviews changes without touching the project. Uses the agent `reviewer` if it is installed | what to review, for example a commit or a branch. Without it: the uncommitted changes, or else the current branch |
| [`fixme`](commands/fixme.md) | Does the work that `FIXME` comments describe. Needs the skill `resolve-fixme` | a path that selects the comments |

## Skills

A skill is a guide for one kind of task: a directory with a `SKILL.md` and, when needed, scripts and reference files. The agent loads it when a task needs it.

| Skill | What it does | Needs |
| --- | --- | --- |
| [`create-github-issue`](skills/create-github-issue/SKILL.md) | Creates a GitHub issue from the templates and labels of the repository | `gh` |
| [`fix-bug`](skills/fix-bug/SKILL.md) | Records a reported bug, finds the cause and fixes it with a test. Stops earlier when you only want it recorded or analysed | nothing |
| [`github-pr-comments`](skills/github-pr-comments/SKILL.md) | Works through the open review comments of a pull request | Bash, `gh`, `jq` |
| [`proof-of-concept`](skills/proof-of-concept/SKILL.md) | Plans and runs a time-limited experiment that answers one question, and reports the result with a recommendation | nothing |
| [`resolve-conflicts`](skills/resolve-conflicts/SKILL.md) | Plans the resolution of merge conflicts, carries it out and checks it | Bash |
| [`resolve-fixme`](skills/resolve-fixme/SKILL.md) | Finds the `FIXME` comments and does the work they describe | Bash, `python3` |

Wissetty already has built-in skills for writing skills, agents, commands, plans and pull request descriptions. `wissetty list skill` shows them.

## Integrations

Wissetty also works with external tools, through hooks and MCP servers. The [list of integrations](integrations/README.md) shows which ones have been tried. Each has a page about the setup, the security and how to turn it off.

## Install

These files tell the agent what to do on your machine, and some skills bring scripts. Read them before you install them.

### Agents and commands

Copy them to the data directory of Wissetty to use them in all your projects. It is usually `~/.wissetty`; [Find your configuration](https://github.com/aigentist/wissetty/blob/main/docs/configuration.md#find-your-configuration) says how to check.

```bash
git clone https://github.com/aigentist/wissetty-extras.git
mkdir -p ~/.wissetty/agents ~/.wissetty/commands
cp -i wissetty-extras/agents/*.md ~/.wissetty/agents/
cp -i wissetty-extras/commands/*.md ~/.wissetty/commands/
```

`cp -i` asks before it replaces a file. For one project, copy to `.wissetty/agents/` and `.wissetty/commands/` in that project instead.

`wissetty agent list` and `wissetty cmd list --custom` show whether they are there.

### Skills

With [`npx skills`](https://github.com/vercel-labs/skills), for all your projects. It installs skills only, no agents or commands:

```bash
npx skills add aigentist/wissetty-extras -g
```

Leave out `-g` to install into the current project only.

Without Node.js, copy the skills you want from the clone:

```bash
mkdir -p ~/.agents/skills
cp -R wissetty-extras/skills/resolve-conflicts ~/.agents/skills/
```

For one project, copy to `.agents/skills/` or `.wissetty/skills/` in that project instead.

## Contribute

- Put an agent in `agents/<id>.md`, a command in `commands/<name>.md` and a skill in `skills/<name>/SKILL.md`. The name in the file and the name of the file or directory are the same.
- Add it to the table in this README.
- Keep it independent of one project: no commands or paths that only work in one repository.
- Give an agent only the tools it needs, and no `provider` or `model`, so that it uses the model the user has chosen.
- Refer to scripts and reference files of a skill relative to its directory.
- Run `python3 scripts/check.py`, which needs [PyYAML](https://pypi.org/project/PyYAML/). It also runs for every pull request.
- Sign off your commits (`git commit -s`), as in the [application repository](https://github.com/aigentist/wissetty/blob/main/CONTRIBUTING.md).

For an integration with an external tool, the skill [`add-integration`](.wissetty/skills/add-integration/SKILL.md) guides an agent through the work. Wissetty finds it in a clone of this repository; ask another agent to read the file.

- Put it in `integrations/<tool>/`, with a `README.md` and the configuration as `mcp.json`, `hooks.json` or both. Add it to the table in [`integrations/README.md`](integrations/README.md).
- Run it with Wissetty yourself. The page names both versions and the date.
- Use the same sections in the same order as the [other pages](integrations/playwright/README.md): what it does, install, configure, check that it works, security and data, turn it off.
- Say that the tool is a separate project, and link to it. Do not add its code.
- Never add credentials. The `headers` of an MCP server can use `{{env.NAME}}`.
- Say under "Security and data" what the tool can access and what it sends where. The commands of a hook run without a question, and an MCP server is someone else's program or service.

The [customization guide](https://github.com/aigentist/wissetty/blob/main/docs/customization.md) describes all fields of agents, commands and skills.

## License

[Apache License 2.0](LICENSE). The skills `create-github-issue`, `github-pr-comments`, `resolve-conflicts` and `resolve-fixme` are based on ForgeCode, see [NOTICE](NOTICE).
