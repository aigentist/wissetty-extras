# RTK

[RTK](https://github.com/rtk-ai/rtk) (Rust Token Killer) is a separate project. This page describes how to use it with Wissetty.

Tested on 2026-12-29 with RTK 0.49.0 and a development build of Wissetty (`feat/254-rtk-hooks`) on Linux. **It does not work with Wissetty 1.0.0:** a hook cannot change a command there, so you see warnings and the original command runs.

## What it does

RTK shortens the output of shell commands before the model reads it, which saves tokens. A hook changes the commands of the agent, for example `git status` to `rtk git status`. Commands that RTK does not know, such as `echo`, run unchanged.

## Install

Follow the [installation guide of RTK](https://github.com/rtk-ai/rtk/blob/master/INSTALL.md). `rtk gain` must work afterwards. If it does not, you may have installed another program that is also called `rtk`.

`rtk init` is not needed: it sets up other tools.

## Configure

Copy [`hooks.json`](hooks.json) to `~/.wissetty/hooks.json`. If you already have this file, add only the object with `"matcher": "shell"` to its `PreToolUse` list. Your other hooks still see the original command.

RTK 0.49.0 leaves out the content of `git diff` and `git show`, because Wissetty turns on the colours of Git ([rtk#3842](https://github.com/rtk-ai/rtk/issues/3842)). The agent then sees only the list of files. This is fixed in RTK, but not released yet. Until then, exclude both commands in the configuration of RTK, `~/.config/rtk/config.toml` on Linux:

```toml
[hooks]
exclude_commands = ["git diff", "git show"]
```

RTK can hide something the agent needs. Tell the agent how to get the full output, in the `AGENTS.md` of your project:

```markdown
The output of shell commands is shortened by RTK. If something is missing, run the command as `rtk proxy <command>`.
```

## Check that it works

Ask for a command in a Git repository:

```bash
wissetty -p "Run git status"
```

Wissetty shows `rtk git status` as the command. `rtk gain` then shows the saved tokens.

## Security and data

- **Access:** RTK runs with your rights. The hook gets every shell command of the agent and runs without a question, before the permission rules are checked.
- **What is sent:** the telemetry of RTK is off until you agree to it. `rtk telemetry status` shows the state, `rtk telemetry disable` turns it off. The shortened output goes to your model provider, as the full output did before.
- **Stored data:** RTK records commands and project paths in a local history, `~/.local/share/rtk/history.db` on Linux, also commands that Wissetty then denies. According to its documentation, it also keeps the full output of failed and shortened commands in `recall.db`; `rtk config recall disabled` turns this off.
- **Turn off the history:** in RTK 0.49.0 `enabled = false` under `[tracking]` has no effect. Set the environment variable `RTK_DB_PATH=/dev/null` where you start Wissetty instead. `rtk gain` then shows no savings.
- **Claude Code:** `rtk hook claude` also reads the permission rules of Claude Code. It leaves a command that they deny unchanged, and Wissetty runs it without RTK.

In [restricted mode](https://github.com/aigentist/wissetty/blob/main/docs/security-and-privacy.md#restricted-mode-and-permission-rules) your rules keep their meaning, because Wissetty checks the original command too:

- An `allow` for `git status` also runs `rtk git status`. RTK needs no rule of its own.
- Do not add an `allow` for `rtk *`. It would also allow `rtk proxy` with any command.
- A `deny` for `git push*` stops `git push`, but not `rtk git push` when the agent writes that itself. `*git push*` stops both.

## Turn it off

Remove the entry from `hooks.json`, and the line from `AGENTS.md`. This does not delete the local data of RTK.
