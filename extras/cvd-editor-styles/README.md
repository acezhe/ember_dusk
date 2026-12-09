# CVD Editor Styles (optional) · CVD 编辑器样式（可选）

**The theme solves color-vision deficiency with color**: `colors.toml` is
calibrated against the Machado protan 1.0 simulation (ΔE ≥ 7 for every
high-frequency syntax pair, see the [CVD section](../../README.md#color-vision-deficiency-cvd)).
Applying the theme is all it takes.

This add-on is a **second, optional channel** on top of the palette — weight
and shape cues: bold + italic keywords, bold warnings, bold + underlined
errors, for Neovim and Helix. It is deliberately *not* part of the theme's
normal install: Omarchy's stock pipeline generates editor colors from
`colors.toml`, and forcing a theme-shipped editor override onto every user
would replace that pipeline, not extend it. Install it only if you want it.

> Note: aether's stock styles only *italicize* keywords, and Helix's stock
> omarchy template adds no weight either — the bold/underline here are
> explicit overrides set by these files, not inherited editor defaults.

```bash
extras/cvd-editor-styles/install.sh              # 安装 / apply
extras/cvd-editor-styles/install.sh --uninstall  # 移除 / revert
omarchy theme set "Ember Dusk"                   # then re-apply / 重新应用主题
```

How it works:

- `helix.toml` — full Helix theme (palette + CVD `modifiers`). `omarchy theme
  set` copies theme-shipped files into the generated theme instead of
  rendering its stock template, and `helix.toml` survives even git-cloned
  installs (it is not on Omarchy's refuse list).
- `neovim.lua` — full aether spec: the same palette in `opts.colors`, plus
  `styles` (bold keywords) and `on_highlights` (diagnostic/ErrorMsg weight +
  underline). Neovim loads it through `~/.config/nvim/lua/plugins/theme.lua`,
  a symlink to the staged theme file.
- `hooks/theme-set.d/cvd-redundancy` — security caveat workaround: for themes
  cloned by `omarchy theme install`, Omarchy discards top-level `*.lua`, so
  this hook re-copies `neovim.lua` into the staged theme after every theme
  set. Harmless for symlink/manual installs (it no-ops when files match).

Re-running `omarchy theme install` re-clones the theme and wipes the copied
files — run `install.sh` again afterwards.
