"""Generate an exact handler map from the current Telegram source."""

from __future__ import annotations

import ast
from pathlib import Path


def generate(source: Path = Path("main.py")) -> str:
    tree = ast.parse(source.read_text(encoding="utf-8"))
    routes: list[tuple[str, str, str, int]] = []
    for node in tree.body:
        if not isinstance(node, ast.AsyncFunctionDef):
            continue
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call) or not isinstance(decorator.func, ast.Attribute):
                continue
            base = decorator.func.value
            if not isinstance(base, ast.Name) or base.id != "dp":
                continue
            kind = decorator.func.attr
            if kind not in {"message", "callback_query"}:
                continue
            trigger = ", ".join(ast.unparse(argument) for argument in decorator.args)
            routes.append((kind, trigger or "all", node.name, node.lineno))
    lines = [
        "# Telegram handler inventory",
        "",
        "Generated from `main.py` with `python -m scripts.route_inventory`. "
        "The trigger column shows the actual aiogram filter expression; dynamic "
        "callback values are covered by their prefix handler. The [feature guide]"
        "(FEATURES.md) explains player and admin behavior in plain language.",
        "",
        f"Total registered message and callback routes: **{len(routes)}**.",
        "",
        "| Update | Trigger | Handler | Source line |",
        "| --- | --- | --- | ---: |",
    ]
    for kind, trigger, handler, line in routes:
        escaped_trigger = trigger.replace("|", "\\|")
        lines.append(f"| {kind} | `{escaped_trigger}` | `{handler}` | {line} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    destination = Path("docs/ROUTES.md")
    destination.write_text(generate(), encoding="utf-8", newline="\n")
    print(destination)
