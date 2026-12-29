---
name: add-integration
description: Add or update a page in integrations/ of this repository, for an external tool that works with Wissetty through a hook or as an MCP server. Use when the user asks to add, describe, test or update an integration, for example a new MCP server or a tool that changes shell commands.
---

# Add Integration

The result is a page that a user can follow step by step, and that says honestly what the tool can access. `scripts/check.py` checks that everything is there. You check that it is right.

Read first: "Contribute" in `README.md`, the list in `integrations/README.md`, and `integrations/playwright/README.md` as the example for structure, length and tone.

## 1. Learn about the tool

- Read the current documentation of the tool, and its source where the documentation is not clear. Do not write from memory.
- Find out: license and owner, what it needs, the latest released version, every option you use, and known problems with that version.
- Find out what it can access, what it sends where, including telemetry, and what it stores on disk.
- Read how Wissetty connects it: [hooks](https://github.com/aigentist/wissetty/blob/main/docs/customization.md#run-your-own-commands-with-hooks) or [MCP servers](https://github.com/aigentist/wissetty/blob/main/docs/mcp.md).

If the tool needs an account, a payment or a token, ask the user before you use one.

## 2. Try it

Run the tool with Wissetty, with the same commands and the same configuration file that the page will show.

- Ask before you install something on the computer of the user. Do not change their configuration of Wissetty or of the tool: set `WISSETTY_CONFIG` to a temporary directory.
- Check that the agent really gets the result, not only that the tool starts. Compare it with the result without the tool.
- Try how to turn it off.
- Note both versions, the operating system and the date.

If you cannot run a step, tell the user. Never write "Tested on" for something that was not run.

## 3. Write the page

Create `integrations/<tool>/README.md` and `mcp.json`, `hooks.json` or both. Use exactly these sections in this order:

| Section | Content |
| --- | --- |
| Before the first section | That the tool is a separate project, with a link. `Tested on <YYYY-MM-DD> with …`, with the versions of Wissetty and the tool |
| `## What it does` | What the agent can do with it, in two or three sentences |
| `## Install` | What is needed, and the commands. Link to the guide of the tool instead of copying it |
| `## Configure` | Where the configuration file goes, for all projects and for one project. Why each option is there. Known problems and their workaround |
| `## Check that it works` | One command to try, and what the user must see |
| `## Security and data` | Access, what is sent where, stored data, and what changes in restricted mode |
| `## Turn it off` | How to remove it, and what stays on the disk |

**MCP server:** pin the version. Use `{{env.NAME}}` in `headers` for a token. Name tools that can do damage, and give rules for `permissions.yaml`. If it reads content from others, such as web pages or issues, say that this content can contain instructions for the agent.

**Hook:** say which event and which tools it uses, how to add it to an existing `hooks.json`, and that it runs without a question, before the permission rules. If it changes or shortens something, say what the agent loses and how to get it back.

Never add code of the tool, credentials, private paths or names. Write in English, in short sentences, and leave out what the user does not need.

## 4. Finish

- Add a row to `integrations/README.md` and fill in every column.
- Run `python3 scripts/check.py`.
- Follow the finished page once from the start.
- Tell the user what you ran, what you did not run, and what surprised you. Commit or publish only when they ask.

To update a page for a new version, repeat steps 2 and 4, and change the versions and the date only for what you ran again.
