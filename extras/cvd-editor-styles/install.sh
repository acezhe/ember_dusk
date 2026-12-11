#!/usr/bin/env bash
# Opt-in installer for the ember-dusk CVD editor styles.
#
# The palette (colors.toml) is the theme's primary color-vision-deficiency
# solution and needs no setup. This add-on layers non-color redundancy
# (bold keywords, bold + underlined errors) on top in Neovim and Helix —
# install it only if you want that second channel.
#
#   ./install.sh              apply
#   ./install.sh --uninstall  remove
#
# After either, re-apply the theme so the configs regenerate:
#   omarchy theme set "Ember Dusk"
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
USER_THEMES="$HOME/.config/omarchy/themes"
HOOKS_DIR="$HOME/.config/omarchy/hooks/theme-set.d"

# The installed theme directory may be spelled after the repo (ember_dusk,
# what `omarchy theme install` clones) or by slug (ember-dusk, hand-made).
find_theme_dir() {
  local d
  for d in "$USER_THEMES/ember-dusk" "$USER_THEMES/ember_dusk" "$USER_THEMES/Ember Dusk"; do
    [[ -d $d ]] && { echo "$d"; return; }
  done
  return 1
}

case "${1:-}" in
  --uninstall)
    if dir=$(find_theme_dir); then
      rm -f "$dir/neovim.lua" "$dir/helix.toml"
    fi
    rm -f "$HOOKS_DIR/cvd-redundancy"
    echo "Removed the optional CVD styles. Re-apply the theme to restore the generated configs:"
    echo '  omarchy theme set "Ember Dusk"'
    ;;
  "")
    dir=$(find_theme_dir) || { echo "No ember-dusk theme directory under $USER_THEMES — install the theme first." >&2; exit 1; }
    # Regenerate the marked blocks from colors.toml so the installed files
    # never lag a palette retune. The committed copies already work without
    # python3; this just refreshes them.
    if command -v python3 >/dev/null 2>&1; then
      python3 "$HERE/gen_styles.py"
    else
      echo "python3 not found; copying the committed generated blocks as-is." >&2
    fi
    cp "$HERE/neovim.lua" "$HERE/helix.toml" "$dir/"
    mkdir -p "$HOOKS_DIR"
    cp "$HERE/hooks/theme-set.d/cvd-redundancy" "$HOOKS_DIR/"
    chmod +x "$HOOKS_DIR/cvd-redundancy"
    echo "Installed into $dir (+ theme-set hook). Apply with:"
    echo '  omarchy theme set "Ember Dusk"'
    echo "Note: re-running \`omarchy theme install\` wipes these files — run this script again afterwards."
    ;;
  *)
    echo "Usage: install.sh [--uninstall]" >&2
    exit 1
    ;;
esac
