# CVD Editor Styles (optional) · CVD 编辑器样式（可选）

**The theme solves color-vision deficiency with color**: `colors.toml` is
calibrated against the Machado protan 1.0 simulation (ΔE ≥ 7 for every
high-frequency syntax pair, see the [CVD section](../../README.md#color-vision-deficiency-cvd)).
Applying the theme is all it takes.

This add-on adds a **second, optional channel** on top of the palette — weight
and shape cues: bold + italic keywords, bold warnings, bold + underlined
errors. It also implements the palette's intended role assignment from one
table (`gen_styles.py`): the keyword family is one color (`in` / `and` / `or`
included), builtin types step down to brown, operators move to the body text
color, inline code keeps the neutral third text level, and docstrings take the
dimmer green (not the string color) so a docstring never reads as a variable —
so `x: int` stops shouting louder than `x`.

Comments drop from the old saturated olive to a neutral warm gray (`#7d7a75`,
3.51:1), so the quiet tier reads as quieter instead of as dimmed prose.
Strings take a true green (`bright_green` `#74c08a`, 6.89:1), docstrings the
dimmer `green` (`#4f9f8f`, 4.77:1) at ΔE 20.9 from body text under protan, and
the number orange is deepened (`#c78a3b`) so strings and numbers separate under
protan: ΔE 15.0, against 5.1 for v1's bright-orange pairing. The string sits
at ΔE 14.3 from a variable, so an f-string interpolation stays legible.

How far this rides Omarchy's own pipeline: **Helix needs no install** — the
repo ships `helix.toml` at its root, Omarchy stages colour-only files with the
theme, and the staged file wins over the stock template. **Neovim needs one
hook** because Omarchy refuses any `*.lua` from a git-cloned theme; the hook
copies the spec from the theme checkout into the staged theme after each
theme set.

> Note: aether's stock styles only *italicize* keywords, and Helix's stock
> omarchy template adds no weight either — the bold/underline here are
> explicit overrides set by these files, not inherited editor defaults.

```bash
extras/cvd-editor-styles/install.sh              # install the Neovim hook / 安装 hook
extras/cvd-editor-styles/install.sh --uninstall  # remove it / 移除
omarchy theme set "Ember Dusk"                   # then re-apply / 重新应用主题
```

How it works:

- `gen_styles.py` — the single role table. It reads `../../colors.toml` and
  renders the marked blocks in `../../helix.toml` (`[palette]` + syntax
  scopes) and `neovim.lua` (palette + `on_highlights`).
  `python3 gen_styles.py --check` fails when the committed files are stale.
  Edit the table, not the blocks.
- `../../helix.toml` — full Helix theme (palette + CVD `modifiers`). It sits
  at the repo root so Omarchy stages it with the theme; `omarchy theme set`
  keeps it instead of rendering the stock template, for symlinked and
  git-cloned installs alike (it is colour-only, so it is not refused).
- `neovim.lua` — full aether spec: the same palette in `opts.colors`, plus
  `styles` (bold keywords) and `on_highlights` (the signature/docstring
  re-map above, and diagnostic/ErrorMsg weight + underline). Neovim loads it
  through `~/.config/nvim/lua/plugins/theme.lua`, a symlink to the staged
  theme file.
- `hooks/theme-set.d/cvd-redundancy` — the one piece a theme cannot ship:
  Omarchy discards top-level `*.lua` from git-cloned themes, so this hook
  copies `neovim.lua` into the staged theme after every theme set. It stays
  inert for other themes (the staged palette no longer matches this theme's
  `colors.toml`).

Uninstalling the hook returns Neovim to Omarchy's stock aether template.
Helix keeps the theme's role mapping either way, because `helix.toml` is part
of the theme.