#!/usr/bin/env python3
"""Align the shell menu / launcher card border with the theme's active-window border.

Omarchy's default shell.toml template gives [menu] and [launcher] a
foreground-tinted border, while popups/notifications/polkit/lock follow
`hyprland.active-border` (the theme accent). This script writes the machine
level override file ~/.config/omarchy/shell.toml (merged key-by-key over the
active theme, hot-reloaded by the shell, survives theme switches and
reinstalls) so those two borders track the window border instead.

Idempotent: existing unrelated content is preserved; a second run is a no-op.

Usage: python3 tools/fix_menu_border.py [--with-selected]
"""

import argparse
import sys
from pathlib import Path

TARGET = Path.home() / ".config/omarchy/shell.toml"
VALUE = "hyprland.active-border"
HEADER = "# Omarchy shell overrides (see your theme repos for what writes here)\n"


def ensure(lines: list[str], section: str, key: str, value: str) -> tuple[list[str], str]:
    """Return (new_lines, status) for `key = "value"` under [section]."""
    rendered = f'{key} = "{value}"'
    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == f"[{section}]")
    except StopIteration:
        if lines and lines[-1].strip():
            lines.append("")
        lines.extend([f"[{section}]", rendered])
        return lines, f"added [{section}] {key}"
    # section body = up to the next header
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].strip().startswith("[")), len(lines))
    for i in range(start + 1, end):
        if lines[i].strip().startswith(f"{key} ") or lines[i].strip() == key:
            if lines[i].strip() == rendered:
                return lines, f"[{section}] {key} already set"
            lines[i] = rendered
            return lines, f"replaced [{section}] {key}"
    lines.insert(start + 1, rendered)
    return lines, f"set [{section}] {key}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--with-selected", action="store_true",
                    help='also override selected-border (row cursor outline)')
    args = ap.parse_args()

    keys = ["border"] + (["selected-border"] if args.with_selected else [])
    lines = TARGET.read_text().splitlines() if TARGET.exists() else [HEADER.rstrip()]
    actions = []
    for section in ("menu", "launcher"):
        for key in keys:
            lines, status = ensure(lines, section, key, VALUE)
            actions.append(status)

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text("\n".join(lines) + "\n")
    for a in actions:
        print(a)
    print(f"\nWrote {TARGET} — the shell hot-reloads it, no restart needed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
