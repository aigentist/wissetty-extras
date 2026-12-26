# Wissetty skills

Skills for [Wissetty](https://github.com/aigent-ist/wissetty) that are useful in any project. A skill is a guide for one kind of task: a directory with a `SKILL.md` and, when needed, scripts and reference files. The agent loads it when a task needs it.

| Skill | What it does | Needs |
| --- | --- | --- |
| [`create-github-issue`](skills/create-github-issue/SKILL.md) | Creates a GitHub issue from the templates and labels of the repository | `gh` |
| [`github-pr-comments`](skills/github-pr-comments/SKILL.md) | Works through the open review comments of a pull request | Bash, `gh`, `jq` |
| [`resolve-conflicts`](skills/resolve-conflicts/SKILL.md) | Plans the resolution of merge conflicts, carries it out and checks it | Bash |
| [`resolve-fixme`](skills/resolve-fixme/SKILL.md) | Finds the `FIXME` comments and does the work they describe | Bash, `python3` |

Wissetty already has built-in skills for writing skills, agents, commands, plans and pull request descriptions. `wissetty list skill` shows them.

## Install

With [`npx skills`](https://github.com/vercel-labs/skills), for all your projects:

```bash
npx skills add aigent-ist/skills -g
```

Leave out `-g` to install into the current project only.

Without Node.js, copy the skills you want:

```bash
git clone https://github.com/aigent-ist/skills.git wissetty-skills
mkdir -p ~/.agents/skills
cp -R wissetty-skills/skills/resolve-conflicts ~/.agents/skills/
```

For one project, copy to `.agents/skills/` or `.wissetty/skills/` in that project instead.

Skills tell the agent what to do on your machine, and some bring scripts. Read a skill before you install it.

## Contribute

- Put a skill in `skills/<name>/SKILL.md`. The directory name and the `name` in the file are the same.
- Keep it independent of one project: no commands or paths that only work in one repository.
- Refer to scripts and reference files relative to the directory of the skill.
- Sign off your commits (`git commit -s`), as in the [application repository](https://github.com/aigent-ist/wissetty/blob/main/CONTRIBUTING.md).

## License

[Apache License 2.0](LICENSE). The first four skills are based on ForgeCode, see [NOTICE](NOTICE).
