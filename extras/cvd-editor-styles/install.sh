#!/usr/bin/env bash
# Opt-in installer for the ember-dusk CVD editor styles.
#
# Most of this add-on ships with the theme: helix.toml at the repo root is
# staged by Omarchy itself (a theme-shipped colour file wins over the stock
# template), so Helix needs no setup. Only Neovim needs a hook, because
# Omarchy refuses *.lua from a git-cloned theme. This script places that
# hook (and removes it again); nothing else is copied.
#
#   ./install.sh              install the theme-set hook
#   ./install.sh --uninstall  remove it
#
# Then re-apply the theme:
#   omarchy theme set "Ember Dusk"
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOOK="$HOME/.config/omarchy/hooks/theme-set.d/cvd-redundancy"

case "${1:-}" in
  --uninstall)
    rm -f "$HOOK"
    echo "Removed the CVD theme-set hook. Re-apply the theme to restore the generated Neovim config:"
    echo '  omarchy theme set "Ember Dusk"'
    ;;
  "")
    mkdir -p "$(dirname "$HOOK")"
    cp "$HERE/hooks/theme-set.d/cvd-redundancy" "$HOOK"
    chmod +x "$HOOK"
    echo "Installed the theme-set hook: $HOOK"
    echo "Helix and the palette need no setup — helix.toml ships with the theme."
    echo 'Apply with:  omarchy theme set "Ember Dusk"'
    ;;
  *)
    echo "Usage: install.sh [--uninstall]" >&2
    exit 1
    ;;
esac