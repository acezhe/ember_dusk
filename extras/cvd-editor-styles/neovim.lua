-- Ember Dusk theme spec for Neovim (aether.nvim) — OPTIONAL CVD add-on
-- (see ../README.md; install via extras/cvd-editor-styles/install.sh).
-- `omarchy theme set` copies this file into the generated theme instead of
-- rendering its stock template, adding the CVD redundancies below on top of
-- the palette. The marked blocks are generated from colors.toml and the role
-- table in gen_styles.py — edit those, not the blocks.
--
-- For themes cloned with `omarchy theme install`, Omarchy discards
-- top-level *.lua; the hook in ./hooks/theme-set.d/ re-applies this spec
-- after every theme set (install.sh sets it up).
return {
  {
    "omacom/aether.nvim",
    branch = "v3",
    name = "aether",
    priority = 1000,
    opts = {
      colors = {
        -- generated from colors.toml by gen_styles.py; do not edit
        -- ember:colors:begin
        bg = "#2b2620",
        dark_bg = "#211d18",
        darker_bg = "#171410",
        lighter_bg = "#3f342a",
        fg = "#f0e6d2",
        dark_fg = "#8a7e6c",
        light_fg = "#c9bda5",
        bright_fg = "#fbf3e2",
        muted = "#7d7a75",
        red = "#e68770",
        yellow = "#d8c477",
        orange = "#bd854b",
        green = "#4f9f8f",
        cyan = "#4cbbc8",
        blue = "#a0cafe",
        magenta = "#c07ba2",
        brown = "#9a6b3d",
        bright_red = "#d97c68",
        bright_yellow = "#ecd9a4",
        bright_green = "#74c08a",
        bright_cyan = "#b9d2da",
        bright_blue = "#adc6ee",
        bright_magenta = "#c07ba2",
        violet = "#a98ee8",
        accent = "#d9a870",
        cursor = "#fbf3e2",
        foreground = "#f0e6d2",
        background = "#2b2620",
        selection = "#4a3a2b",
        selection_foreground = "#fbf3e2",
        selection_background = "#4a3a2b",
        -- ember:colors:end
      },

      -- CVD non-color redundancy: aether's default italicizes keywords;
      -- bold them so syntax roles survive when hue is unreliable.
      styles = {
        comments = { italic = true },
        keywords = { bold = true, italic = true },
        functions = {},
        variables = {},
      },

      on_highlights = function(hl, _c)
        -- Signature roles (builtin type below parameter, operators at text
        -- color, docstrings at string color) live in one table in
        -- gen_styles.py, which also feeds helix.toml. See ../README.md for the
        -- rationale.
        -- ember:roles:begin
        hl["@keyword"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.return"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.conditional"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.repeat"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.exception"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.import"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.storage"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.function"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@keyword.operator"] = { fg = _c.bright_magenta, bold = true, italic = true }
        hl["@function"] = { fg = _c.violet, bold = true }
        hl["@function.call"] = { fg = _c.violet, bold = true }
        hl["@function.method"] = { fg = _c.violet, bold = true }
        hl["@function.method.call"] = { fg = _c.violet, bold = true }
        hl["@function.builtin"] = { fg = _c.violet, bold = true }
        hl["@function.macro"] = { fg = _c.bright_magenta }
        hl["@type"] = { fg = _c.yellow, bold = true }
        hl["@type.definition"] = { fg = _c.yellow, bold = true }
        hl["@type.builtin"] = { fg = _c.brown }
        hl["@constant"] = { fg = _c.bright_green }
        hl["@constant.builtin"] = { fg = _c.bright_green }
        hl["@boolean"] = { fg = _c.bright_green }
        hl["@number"] = { fg = _c.bright_green }
        hl["@number.float"] = { fg = _c.bright_green }
        hl["@string"] = { fg = _c.orange }
        hl["@string.documentation"] = { fg = _c.orange }
        hl["@comment"] = { fg = _c.muted, italic = true }
        hl["@variable"] = { fg = _c.fg }
        hl["@variable.parameter"] = { fg = _c.blue }
        hl["@variable.member"] = { fg = _c.cyan }
        hl["@operator"] = { fg = _c.fg }
        hl["@markup.raw"] = { fg = _c.light_fg }
        -- ember:roles:end

        -- Diagnostics otherwise differ only by red vs orange, which a
        -- protan/deutan viewer cannot separate. Weight carries severity:
        -- errors are bold + underlined, warnings bold.
        local function emphasize(group, style)
          local h = hl[group]
          if type(h) ~= "table" then return end -- never clobber a linked group
          for k, v in pairs(style) do h[k] = v end
          hl[group] = h
        end

        for _, group in ipairs({
          "DiagnosticError",
          "DiagnosticVirtualTextError",
          "DiagnosticFloatingError",
          "ErrorMsg",
        }) do
          emphasize(group, { bold = true, underline = true })
        end

        for _, group in ipairs({
          "DiagnosticWarn",
          "DiagnosticVirtualTextWarn",
          "DiagnosticFloatingWarn",
        }) do
          emphasize(group, { bold = true })
        end
      end,
    },
  },
  {
    "LazyVim/LazyVim",
    opts = {
      colorscheme = "aether",
    },
  },
}
