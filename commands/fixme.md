---
name: fixme
description: Do the work that the FIXME comments describe, in the whole project or in the path you name
---

Do the work that the `FIXME` comments in this project describe, with the skill `resolve-fixme`.

If this skill is not available to you, do not start. Say that it can be installed for all projects with `npx skills add aigent-ist/wissetty-extras --skill resolve-fixme -g`, or copied as https://github.com/aigent-ist/wissetty-extras describes, and stop.

{{#if parameters}}Work on the comments selected by: {{parameters}}

A path selects the comments, not the files you may change: the work that a comment describes can need changes in other files too.{{else}}Work on all `FIXME` comments in the project.{{/if}}
