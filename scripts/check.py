#!/usr/bin/env python3
"""Check the agents, commands, skills and integrations in this repository.

Usage: check.py [DIRECTORY]   (default: the repository this script is in)
Needs PyYAML.
"""

import json
import re
import sys
from pathlib import Path

import yaml

# "Tool names" in docs/customization.md of the application.
TOOLS = {
    "search", "read", "write", "patch", "multi_patch", "undo", "remove", "shell",
    "fetch", "skill", "plan", "todo_write", "todo_read", "task", "mcp_*",
}  # fmt: skip


class Loader(yaml.SafeLoader):
    """Refuses duplicate fields, as Wissetty does. PyYAML keeps the last one."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key, _ in node.value:
            if key.value in seen:
                raise yaml.YAMLError(f"field `{key.value}` appears twice")
            seen.add(key.value)
        return super().construct_mapping(node, deep)


def is_text(value):
    return isinstance(value, str) and value.strip() != ""


def front_matter(path):
    """Return the fields of a file, or raise ValueError with the reason."""
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise ValueError(f"cannot be read as UTF-8: {error}") from error
    match = re.match(r"---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n(.*))?\Z", text, re.DOTALL)
    if not match:
        raise ValueError("does not start with front matter between two `---` lines")
    try:
        fields = yaml.load(match[1], Loader)
    except yaml.YAMLError as error:
        raise ValueError(f"invalid front matter: {error}") from error
    if not isinstance(fields, dict):
        raise ValueError("front matter has no fields")
    if not is_text(match[2]):
        raise ValueError("has no text after the front matter")
    return fields


def check_entry(path, expected_name, required, allowed=None):
    """Yield the problems of one agent, command or skill."""
    try:
        fields = front_matter(path)
    except ValueError as error:
        yield str(error)
        return
    for field in required:
        if not is_text(fields.get(field)):
            yield f"`{field}` must be a text that is not empty"
    name = fields.get(required[0])
    if is_text(name) and name != expected_name:
        yield f"`{required[0]}` is `{name}`, but the file or directory is `{expected_name}`"
    if allowed is None:
        return
    for field in fields:
        if field not in allowed:
            yield f"unknown field `{field}`; if Wissetty has it, add it to scripts/check.py"
    if "tools" in allowed:
        tools = fields.get("tools")
        if not isinstance(tools, list) or not tools or not all(map(is_text, tools)):
            yield "`tools` must be a list of tool names that is not empty"
        else:
            for tool in tools:
                if tool not in TOOLS:
                    yield f"unknown tool `{tool}`; if Wissetty has it, add it to scripts/check.py"


def relative_links(path):
    """Return the links of a Markdown file to other files, without anchors."""
    return {
        link.split("#")[0]
        for link in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8"))
        if not re.match(r"[a-z]+:|#", link)
    }


def check(root):
    """Yield (path, problem) for the whole repository."""
    entries = []
    for kind, required, allowed in (
        ("agents", ("id", "title", "description"), {"id", "title", "description", "tools"}),
        ("commands", ("name", "description"), {"name", "description"}),
    ):
        for path in sorted((root / kind).iterdir()):
            if path.suffix != ".md" or not path.is_file():
                yield path, "only `.md` files belong here"
                continue
            entries.append(path)
            for problem in check_entry(path, path.stem, required, allowed):
                yield path, problem
    for directory in sorted((root / "skills").iterdir()):
        path = directory / "SKILL.md"
        entries.append(path)
        for problem in check_entry(path, directory.name, ("name", "description")):
            yield path, problem

    integrations = []
    for directory in sorted(filter(Path.is_dir, (root / "integrations").iterdir())):
        page = directory / "README.md"
        integrations.append(page)
        if not page.is_file():
            yield page, "is missing"
        for path in sorted(directory.rglob("*.json")):
            try:
                json.loads(path.read_bytes())
            except ValueError as error:
                yield path, f"invalid JSON: {error}"

    for readme, listed in (
        (root / "README.md", entries),
        (root / "integrations" / "README.md", integrations),
    ):
        links = relative_links(readme)
        for link in sorted(links):
            if not (readme.parent / link).exists():
                yield readme, f"links to `{link}`, which does not exist"
        for path in listed:
            if path.relative_to(readme.parent).as_posix() not in links:
                yield path, f"is not linked in {readme.relative_to(root)}"


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent).resolve()
    problems = [f"{path.relative_to(root)}: {problem}" for path, problem in check(root)]
    print("\n".join(problems) or "All agents, commands, skills and integrations are valid.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
