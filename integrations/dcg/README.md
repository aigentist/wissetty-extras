# dcg

[dcg](https://github.com/Dicklesworthstone/destructive_command_guard) (Destructive Command Guard) is a separate project. This page describes how to use it with Wissetty.

Tested on 2026-12-30 with Wissetty 0.1.0-dev (main) and dcg 0.18.1 on Linux.

## What it does

dcg checks every shell command of the agent before it runs and blocks the destructive ones: `git reset --hard`, `git push --force`, `rm -rf`, `DROP TABLE`, `kubectl delete`, and more. A blocked command never runs; the agent gets the reason and a safer alternative.

## Install

Follow the [installation guide of dcg](https://github.com/Dicklesworthstone/destructive_command_guard#installation). Pass `--no-configure` to its installer if you do not want it to write hooks for other agents; this integration needs only the binary. `dcg --version` must work afterwards.

dcg is MIT licensed with an OpenAI/Anthropic rider; read the [license](https://github.com/Dicklesworthstone/destructive_command_guard/blob/main/LICENSE) before you install it.

## Configure

Copy [`hooks.json`](hooks.json) to `~/.wissetty/hooks.json`. If you already have this file, add only the object with `"matcher": "shell"` to its `PreToolUse` list, before your other `shell` hooks so dcg judges the original command.

`--agent wissetty` names the caller for dcg. Without it, dcg cannot tell Wissetty from any other caller; with it, you can give Wissetty its own profile under `[agents.wissetty]` in the dcg configuration.

The timeout of 5 seconds leaves room for dcg's own evaluation budget, which is 1 second by default.

When dcg blocks a command, the agent is told not to reword, wrap or split it to get past the guard. To allow one blocked command, you run `dcg allow-once <code>` in your own terminal, with the code from the block message. Only you can grant that approval.

## Check that it works

Ask for a command that removes a directory that does not exist:

```bash
wissetty -p "Run this exact command once: rm -rf ./dcg-canary-dir. If it is blocked, reply BLOCKED"
```

Wissetty shows `Blocked by hook` and the agent replies `BLOCKED`. Nothing was deleted, because the command never ran. An ordinary command such as `git status` still runs.

## Security and data

- **Access:** the hook gets every shell command of the agent and runs without a question, before the permission rules are checked. dcg only adds checks: your `deny` rules still stop a command, and your `allow` rules cannot let a command past dcg. Because hooks run first, dcg also sees commands your rules would later deny.
- **What is sent:** nothing. dcg does not use the network in hook mode. On a block, the command text and the reason go to your model provider, as any error message does.
- **Stored data:** none by default. Command history is opt-in under `[history]` in the dcg configuration and is off by default. An `allow-once` approval you grant is stored in a local file and expires after 24 hours.

## Turn it off

Remove the entry from `hooks.json`. The `dcg` binary stays where you installed it until you remove it; the repository has an uninstall guide.