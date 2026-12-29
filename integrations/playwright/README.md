# Playwright MCP

[Playwright MCP](https://github.com/microsoft/playwright-mcp) is a separate project by Microsoft. This page describes how to use it with Wissetty.

Tested on 2026-12-29 with Wissetty 1.0.0, Playwright MCP 0.0.88 and Node.js 22 on Linux.

## What it does

The agent gets tools to open web pages, click, type, read the page and take screenshots. It can, for example, check a change in your web application in a real browser.

## Install

You need Node.js 20 or later. `npx` downloads the server at the first start. Install the browser once:

```bash
npx -y @playwright/mcp@0.0.88 install-browser chromium
```

## Configure

Add the server for all your projects:

```bash
wissetty mcp import --scope user '{"mcpServers":{"playwright":{"command":"npx","args":["-y","@playwright/mcp@0.0.88","--browser","chromium","--headless","--isolated"]}}}'
```

Or copy the entry from [`mcp.json`](mcp.json) to `~/.wissetty/.mcp.json`. For one project, use `.mcp.json` in its directory; Wissetty asks before it uses that file.

| Argument | Meaning |
| --- | --- |
| `@0.0.88` | The tested version. If you change it, run `install-browser` with the new version |
| `--browser chromium` | Uses the browser installed above. Without it, the server needs Google Chrome |
| `--headless` | Hides the browser. Remove it to watch the agent; this needs a graphical desktop |
| `--isolated` | Keeps cookies and logins in memory only. Without it, they stay in a profile on disk |

The server writes page snapshots, console logs and screenshots to `.playwright-mcp/` in the project. Add this directory to `.gitignore`.

## Check that it works

`wissetty mcp list` shows the server with tools such as `mcp_playwright_tool_browser_navigate`. It needs a default model. Then ask:

```bash
wissetty -p "Open https://example.com in the browser and tell me the heading"
```

If the answer says that the browser is not installed, run the command under [Install](#install) with the version from your configuration.

## Security and data

- **Access:** the agent can act on every page it opens, with your rights if the browser is logged in there. The browser also reaches `localhost` and your internal network. The tool `browser_run_code_unsafe` runs code that the agent writes.
- **What is sent:** the text and the screenshots that the agent reads go to your model provider. The websites see a visit as from any browser.
- **Misleading pages:** a page can contain instructions meant for the agent. Open only pages you trust, and do not log in to important accounts.
- **Not a boundary:** according to Playwright MCP, `--allowed-origins` and `--blocked-origins` are not a security boundary.
- **Stored data:** the files in `.playwright-mcp/` can contain the content of the pages. Without `--isolated`, the profile with your logins is in `ms-playwright-mcp` in the cache directory of your user.

In [restricted mode](https://github.com/aigentist/wissetty/blob/main/docs/security-and-privacy.md#restricted-mode-and-permission-rules) Wissetty asks before it uses the tools. To allow them without a question, except `browser_run_code_unsafe`, add these rules to `permissions.yaml`:

```yaml
policies:
  - permission: allow
    rule:
      mcp: "mcp_playwright_tool_*"
  - permission: deny
    rule:
      mcp: "mcp_playwright_tool_browser_run_code_unsafe"
```

## Turn it off

Set `"disable": true` in the entry to keep the configuration, or remove the server:

```bash
wissetty mcp remove --scope user playwright
```

This does not delete the browser, the profile or the files in `.playwright-mcp/`.
