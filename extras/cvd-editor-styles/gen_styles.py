#!/usr/bin/env python3
"""Generate the CVD editor role mappings from one table.

The palette lives in ../../colors.toml. Every syntax role is assigned a
palette key exactly once, below, and both editors are rendered from it:

  * helix.toml  -- at the repo root: the `[palette]` block and the syntax
                   scopes (between the ember:palette / ember:roles markers).
                   Omarchy stages it with the theme (colour-only files are
                   welcome), and the staged file wins over its stock template.
  * neovim.lua  -- here, next to this script: the `opts.colors` table and the
                   `on_highlights` role overrides (between the ember:colors /
                   ember:roles markers). Omarchy refuses `*.lua` from a
                   git-cloned theme, so the hook in hooks/theme-set.d copies
                   this file into the staged theme after each theme set.

Why a table: the theme previously wrote the role mapping three times (README,
aether overrides, Helix scopes) and they drifted, e.g. parameters were cyan in
Neovim and magenta in Helix, numbers orange in Neovim and yellow in Helix.

Why these roles (see ../README.md for the longer version):
  * builtin types (int, str, list) sit on brown, a low-chroma step of the
    literal hue (brown h67 vs orange h68), so an annotation stays quieter than
    its parameter. dark_fg was tried first and rejected: under protan it is
    ΔE 3.9 from muted (comments), i.e. invisible next to prose;
    brown scores 8.8 and comments are italic, so the pair stays separable.
  * operators are fg, punctuation rather than a semantic color, which is also
    what stock themes do; light_fg stays on the inline-code tier so it does
    not sit unused.
  * comments are a neutral warm gray: the old muted was a saturated olive
    (C 17, h 91) sitting on the body-text hue, so it read as dimmed prose
    instead of a quieter tier. Stock themes keep comments at C < 7 or on a
    cool hue, which is what muted now measures (C 2, h 84).
  * strings and docstrings are green (bright_green, h 151, C 42, L* 68). A docstring
    sits beside variables and parameters, not beside other strings, so it takes
    the string color; under protan it is 16.9 from body text and 21.1 from
    comments, the two things it actually sits beside. In the earlier gold
    version the docstring sat 16.6 from comments but a gold string sat 4.5 from
    the error red, which is why the gold moved off the strings.
  * numbers, booleans and constants take orange (h 68, C 62, L* 64): values
    without quotes. The step is saturated amber, not the muted gold it
    replaces, and the chroma is load-bearing: the muted gold sat 4.5 from the
    error red under protan, the amber holds 13.8 and 12.9 from error and danger
    red. Its tight pairs are the annotation yellow (14.7 protan / 11.3 deutan)
    and the error red under deutan (9.7); type is bold and errors carry weight
    plus underline in this add-on.
  * functions use `violet` (h 305, C 51): under protan/deutan the surviving
    blue-yellow band has no free hue left for an identifier color, so the one
    saturated cool hue goes to short, bold tokens, and parameters move to a
    pale blue to make room (13.9 / 11.4 apart).
  * constants and booleans use the number color instead of their own cream
    step: stock themes fold them into the numeric family, and the old cream
    sat 5.1 from the type yellow under protan, i.e. a duplicate.

Run with no arguments to rewrite both files. `--check` exits non-zero when the
files are stale (useful in CI).
"""
import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PALETTE = HERE.parents[1] / "colors.toml"

# --- palette keys exposed to Neovim (lua_key = colors.toml key) --------------
LUA_COLORS = [
    ("bg", "background"),
    ("dark_bg", "dark_background"),
    ("darker_bg", "darker_background"),
    ("lighter_bg", "lighter_background"),
    ("fg", "foreground"),
    ("dark_fg", "dark_foreground"),
    ("light_fg", "light_foreground"),
    ("bright_fg", "bright_foreground"),
    ("muted", "muted"),
    ("red", "red"),
    ("yellow", "yellow"),
    ("orange", "orange"),
    ("green", "green"),
    ("cyan", "cyan"),
    ("blue", "blue"),
    ("magenta", "magenta"),
    ("brown", "brown"),
    ("bright_red", "bright_red"),
    ("bright_yellow", "bright_yellow"),
    ("bright_green", "bright_green"),
    ("bright_cyan", "bright_cyan"),
    ("bright_blue", "bright_blue"),
    ("bright_magenta", "bright_magenta"),
    ("violet", "violet"),
    ("accent", "accent"),
    ("cursor", "bright_foreground"),
    ("foreground", "foreground"),
    ("background", "background"),
    ("selection", "selection"),
    ("selection_foreground", "bright_foreground"),
    ("selection_background", "selection"),
]

# --- Neovim highlight groups: (capture, palette key, extra styles) ----------
# The keyword family is one color in every editor; the weight/italic pair is
# the add-on's non-color redundancy.
NVIM_ROLES = [
    ("@keyword", "bright_magenta", ("bold", "italic")),
    ("@keyword.return", "bright_magenta", ("bold", "italic")),
    ("@keyword.conditional", "bright_magenta", ("bold", "italic")),
    ("@keyword.repeat", "bright_magenta", ("bold", "italic")),
    ("@keyword.exception", "bright_magenta", ("bold", "italic")),
    ("@keyword.import", "bright_magenta", ("bold", "italic")),
    ("@keyword.storage", "bright_magenta", ("bold", "italic")),
    ("@keyword.function", "bright_magenta", ("bold", "italic")),
    ("@keyword.operator", "bright_magenta", ("bold", "italic")),
    ("@function", "violet", ("bold",)),
    ("@function.call", "violet", ("bold",)),
    ("@function.method", "violet", ("bold",)),
    ("@function.method.call", "violet", ("bold",)),
    ("@function.builtin", "violet", ("bold",)),
    ("@function.macro", "bright_magenta", ()),
    ("@type", "yellow", ("bold",)),
    ("@type.definition", "yellow", ("bold",)),
    ("@type.builtin", "brown", ()),
    ("@constant", "orange", ()),
    ("@constant.builtin", "orange", ()),
    ("@boolean", "orange", ()),
    ("@number", "orange", ()),
    ("@number.float", "orange", ()),
    ("@string", "bright_green", ()),
    ("@string.documentation", "bright_green", ()),
    ("@comment", "muted", ("italic",)),
    ("@variable", "fg", ()),
    ("@variable.parameter", "blue", ()),
    ("@variable.member", "cyan", ()),
    ("@operator", "fg", ()),
    ("@markup.raw", "light_fg", ()),
]

# --- Helix scopes: (scope, palette key, modifiers) --------------------------
# Colors mirror NVIM_ROLES role for role; weights follow each editor's
# convention (Helix keeps only keywords bold, Neovim also bolds types and
# functions through aether's stock styles).
HELIX_ROLES = [
    ("keyword", "bright_magenta", ("bold",)),
    ("keyword.control", "bright_magenta", ("bold", "italic")),
    ("function", "violet", ()),
    ("function.builtin", "violet", ()),
    ("function.macro", "bright_magenta", ()),
    ("type", "yellow", ()),
    ("type.builtin", "brown", ()),
    ("constant", "orange", ()),
    ("constant.builtin", "orange", ()),
    ("boolean", "orange", ()),
    ("constant.numeric", "orange", ()),
    ("constant.character", "bright_green", ()),
    ("string", "bright_green", ()),
    ("comment", "muted", ("italic",)),
    ("variable", "foreground", ()),
    ("variable.builtin", "foreground", ()),
    ("variable.parameter", "blue", ()),
    ("variable.other.member", "cyan", ()),
    ("operator", "foreground", ()),
    ("markup.raw", "light_fg", ()),
]

HELIX_PALETTE = [
    ("background", "background"),
    ("foreground", "foreground"),
    ("lighter_background", "lighter_background"),
    ("cursor", "bright_foreground"),
    ("selection_background", "selection"),
    ("selection_foreground", "bright_foreground"),
    ("color0", "background"),
    ("color1", "red"),
    ("color2", "green"),
    ("color3", "yellow"),
    ("color4", "blue"),
    ("color5", "magenta"),
    ("color6", "cyan"),
    ("color7", "foreground"),
    ("color8", "muted"),
    ("muted", "muted"),
    ("dark_background", "dark_background"),
    ("darker_background", "darker_background"),
    ("bright_foreground", "bright_foreground"),
    ("dark_fg", "dark_foreground"),
    ("light_fg", "light_foreground"),
    ("accent", "accent"),
    ("violet", "violet"),
    ("orange", "orange"),
    ("brown", "brown"),
    ("bright_red", "bright_red"),
    ("bright_yellow", "bright_yellow"),
    ("bright_green", "bright_green"),
    ("bright_cyan", "bright_cyan"),
    ("bright_blue", "bright_blue"),
    ("bright_magenta", "bright_magenta"),
]


def render_lua_colors(pal):
    out = []
    for key, src in LUA_COLORS:
        out.append(f'        {key} = "{pal[src]}",')
    return out


def render_lua_roles():
    out = []
    for capture, key, styles in NVIM_ROLES:
        attrs = [f"fg = _c.{key}"] + [f"{s} = true" for s in styles]
        out.append(f'        hl["{capture}"] = {{ {", ".join(attrs)} }}')
    return out


def render_helix_palette(pal):
    out = []
    for key, src in HELIX_PALETTE:
        out.append(f'{key} = "{pal[src]}"')
    return out


def render_helix_roles():
    out = []
    for scope, key, mods in HELIX_ROLES:
        if mods:
            mods_lua = ", ".join(f'"{m}"' for m in mods)
            out.append(f'"{scope}" = {{ fg = "{key}", modifiers = [{mods_lua}] }}')
        else:
            out.append(f'"{scope}" = "{key}"')
    return out


def replace_block(text, begin, end, body):
    """Replace the lines between two marker lines (markers stay put)."""
    lines = text.splitlines()
    try:
        i = next(n for n, line in enumerate(lines) if line.strip() == begin)
        j = next(n for n, line in enumerate(lines) if line.strip() == end)
    except StopIteration:
        raise SystemExit(f"marker not found: {begin!r} .. {end!r}")
    if j <= i:
        raise SystemExit(f"markers out of order: {begin!r} .. {end!r}")
    return "\n".join(lines[: i + 1] + body + lines[j:]) + "\n"


def main():
    pal = tomllib.loads(PALETTE.read_text())
    lua_path = HERE / "neovim.lua"
    helix_path = HERE.parents[1] / "helix.toml"

    lua = lua_path.read_text()
    lua = replace_block(lua, "-- ember:colors:begin", "-- ember:colors:end",
                        render_lua_colors(pal))
    lua = replace_block(lua, "-- ember:roles:begin", "-- ember:roles:end",
                        render_lua_roles())

    helix = helix_path.read_text()
    helix = replace_block(helix, "# ember:roles:begin", "# ember:roles:end",
                          render_helix_roles())
    helix = replace_block(helix, "# ember:palette:begin", "# ember:palette:end",
                          render_helix_palette(pal))

    check = "--check" in sys.argv[1:]
    stale = []
    for path, text in ((lua_path, lua), (helix_path, helix)):
        old = path.read_text()
        if old == text:
            continue
        stale.append(path.name)
        if not check:
            path.write_text(text)

    if check and stale:
        print("stale: " + ", ".join(stale) + " (run gen_styles.py)")
        raise SystemExit(1)
    if not check:
        print("updated: " + (", ".join(stale) if stale else "nothing (already current)"))


if __name__ == "__main__":
    main()