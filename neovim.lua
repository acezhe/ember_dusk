-- Ember Dusk theme spec for Neovim (aether.nvim). Omarchy's `theme set`
-- copies this file into the generated theme instead of rendering its stock
-- template, so anyone applying the theme gets the CVD redundancies below
-- with no extra setup. The colors block mirrors colors.toml — if you retune
-- the palette, update it here too.
--
-- If you installed via `omarchy theme install` (git clone), Omarchy refuses
-- theme-shipped *.lua files; run the bundled hook once to restore this spec
-- after every theme set:
--   cp hooks/theme-set.d/* ~/.config/omarchy/hooks/theme-set.d/
return {
  {
    "omacom/aether.nvim",
    branch = "v3",
    name = "aether",
    priority = 1000,
    opts = {
      colors = {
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
