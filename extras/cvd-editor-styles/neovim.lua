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
        lighter_bg = "#3b342a",
        fg = "#f0e6d2",
        dark_fg = "#8a7e6c",
        light_fg = "#c9bda5",
        bright_fg = "#fbf3e2",
        muted = "#8d8164",
        red = "#e68770",
        yellow = "#dfbe72",
        orange = "#e2973f",
        green = "#4f9f8f",
        cyan = "#7aa6b2",
        blue = "#7e9cc4",
        magenta = "#c07ba2",
        brown = "#a1703f",
        bright_red = "#f39b85",
        bright_yellow = "#ecd9a4",
        bright_green = "#6fc0b0",
        bright_cyan = "#b9d2da",
        bright_blue = "#adc6ee",
        bright_magenta = "#b36a92",
        accent = "#d9a870",
        cursor = "#fbf3e2",
        foreground = "#f0e6d2",
        background = "#2b2620",
        selection = "#463f35",
        selection_foreground = "#fbf3e2",
        selection_background = "#463f35",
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
        -- Signature roles (builtin type below parameter, neutral operators,
        -- docstrings on the secondary-text tier) live in one table in gen_styles.py, which also
        -- feeds helix.toml. See ../README.md for the rationale.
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
        hl["@function"] = { fg = _c.blue, bold = true }
        hl["@function.call"] = { fg = _c.blue, bold = true }
        hl["@function.method"] = { fg = _c.blue, bold = true }
        hl["@function.method.call"] = { fg = _c.blue, bold = true }
        hl["@function.builtin"] = { fg = _c.blue, bold = true }
        hl["@function.macro"] = { fg = _c.bright_magenta }
        hl["@type"] = { fg = _c.yellow, bold = true }
        hl["@type.definition"] = { fg = _c.yellow, bold = true }
        hl["@type.builtin"] = { fg = _c.brown }
        hl["@constant"] = { fg = _c.bright_yellow }
        hl["@constant.builtin"] = { fg = _c.bright_yellow }
        hl["@boolean"] = { fg = _c.bright_yellow }
        hl["@number"] = { fg = _c.orange }
        hl["@number.float"] = { fg = _c.orange }
        hl["@string"] = { fg = _c.green }
        hl["@string.documentation"] = { fg = _c.light_fg }
        hl["@comment"] = { fg = _c.muted, italic = true }
        hl["@variable"] = { fg = _c.fg }
        hl["@variable.parameter"] = { fg = _c.cyan, italic = true }
        hl["@variable.member"] = { fg = _c.cyan }
        hl["@operator"] = { fg = _c.light_fg }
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
