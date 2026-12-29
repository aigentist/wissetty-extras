# Integrations

External tools that work with [Wissetty](https://github.com/aigentist/wissetty) through its [hooks](https://github.com/aigentist/wissetty/blob/main/docs/customization.md#run-your-own-commands-with-hooks) or as an [MCP server](https://github.com/aigentist/wissetty/blob/main/docs/mcp.md). Each page says how to set up the tool, what it can access and how to turn it off.

These tools are separate projects with their own licenses. Wissetty does not contain or install them.

| Integration | Purpose | Through | Needs | Tested with |
| --- | --- | --- | --- | --- |
| [Playwright MCP](playwright/README.md) | Lets the agent open and use web pages in a browser | MCP server | Node.js 20 or later | Wissetty 1.0.0, Playwright MCP 0.0.88 |
| [RTK](rtk/README.md) | Shortens the output of shell commands to save tokens | Hook | `rtk` | Wissetty 1.1.0, RTK 1.4.0. Not with Wissetty 1.0.0 |
| [dcg](dcg/README.md) | Blocks destructive shell commands before they run | Hook | `dcg` | Wissetty 0.1.0-dev (main), dcg 0.18.1 |

To add one, see [Contribute](../README.md#contribute).
