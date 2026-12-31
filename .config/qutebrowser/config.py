config.load_autoconfig(True)

# Core behavior & privacy
c.auto_save.session = True
c.content.blocking.method = "both"
c.content.autoplay = False
c.content.pdfjs = False
c.downloads.position = "bottom"
c.downloads.remove_finished = 5000
c.tabs.last_close = "close"
c.tabs.show = "multiple"
c.tabs.padding = {"top": 4, "bottom": 4, "left": 8, "right": 8}

# External editor (press Ctrl+e inside any text box to edit in Neovim)
c.editor.command = ["foot", "-e", "nvim", "{file}", "-c", "normal {line}G{column0}l"]

# Fast search bangs (use with `o` or `O`, e.g., `O aw sway`)
c.url.searchengines = {
    "DEFAULT": "https://www.google.com/search?q={}",
    "g": "https://www.google.com/search?q={}",
    "aw": "https://wiki.archlinux.org/index.php?search={}",
    "gh": "https://github.com/search?q={}",
    "yt": "https://www.youtube.com/results?search_query={}",
    "cpp": "https://en.cppreference.com/mwiki/index.php?search={}",
    "r": "https://www.reddit.com/search/?q={}",
}

# Fonts & Dark Mode
c.fonts.default_family = "JetBrainsMono Nerd Font"
c.fonts.default_size = "10pt"
c.colors.webpage.preferred_color_scheme = "dark"
c.colors.webpage.bg = "#111318"
c.colors.webpage.darkmode.enabled = True
c.colors.webpage.darkmode.policy.images = "never"

# Flat Dark Palette (#111318 bg, #1a1e26 surface, #5294e2 accent)
bg = "#111318"
surface = "#1a1e26"
fg = "#e6eaf2"
muted = "#7b8496"
accent = "#5294e2"
green = "#98c379"
red = "#e06c75"

c.colors.statusbar.normal.bg = bg
c.colors.statusbar.normal.fg = fg
c.colors.statusbar.insert.bg = accent
c.colors.statusbar.insert.fg = bg
c.colors.statusbar.command.bg = bg
c.colors.statusbar.command.fg = fg
c.colors.statusbar.passthrough.bg = green
c.colors.statusbar.passthrough.fg = bg
c.colors.statusbar.url.fg = fg
c.colors.statusbar.url.success.https.fg = green
c.colors.statusbar.url.hover.fg = accent

c.colors.tabs.bar.bg = bg
c.colors.tabs.odd.bg = bg
c.colors.tabs.even.bg = bg
c.colors.tabs.odd.fg = muted
c.colors.tabs.even.fg = muted
c.colors.tabs.selected.odd.bg = surface
c.colors.tabs.selected.even.bg = surface
c.colors.tabs.selected.odd.fg = accent
c.colors.tabs.selected.even.fg = accent
c.colors.tabs.indicator.start = accent
c.colors.tabs.indicator.stop = green
c.colors.tabs.indicator.error = red

c.colors.completion.odd.bg = bg
c.colors.completion.even.bg = surface
c.colors.completion.fg = fg
c.colors.completion.category.bg = bg
c.colors.completion.category.fg = accent
c.colors.completion.category.border.top = surface
c.colors.completion.category.border.bottom = surface
c.colors.completion.item.selected.bg = accent
c.colors.completion.item.selected.fg = bg
c.colors.completion.item.selected.border.top = accent
c.colors.completion.item.selected.border.bottom = accent
c.colors.completion.match.fg = accent

c.colors.hints.bg = accent
c.colors.hints.fg = bg
c.colors.hints.match.fg = fg
c.hints.border = "1px solid #111318"
c.hints.radius = 0

c.colors.downloads.bar.bg = bg
c.colors.downloads.start.bg = accent
c.colors.downloads.start.fg = bg
c.colors.downloads.stop.bg = green
c.colors.downloads.stop.fg = bg
c.colors.downloads.error.bg = red
c.colors.downloads.error.fg = bg

# Custom keybinds
config.bind(",m", "spawn --detach mpv {url}")
config.bind(",M", "hint links spawn --detach mpv {hint-url}")
config.bind(",d", "config-cycle colors.webpage.darkmode.enabled")
config.bind("xb", "config-cycle statusbar.show always never")
config.bind("xt", "config-cycle tabs.show always never")
config.bind("xx", "config-cycle statusbar.show always never;; config-cycle tabs.show always never")

# Insert mode behavior (mouse clicks & auto-focused fields)
c.input.insert_mode.auto_enter = True
c.input.insert_mode.auto_leave = True
c.input.insert_mode.auto_load = True

# Make 'o' open in a new tab and 'O' open in the current tab
config.bind("o", "cmd-set-text -s :open -t")
config.bind("O", "cmd-set-text -s :open")

config.bind("go", "cmd-set-text :open -t -r {url:pretty}")
config.bind("gO", "cmd-set-text :open {url:pretty}")

config.bind("f", "hint all tab")
config.bind("F", "hint")

# Silence repetitive website permission prompts
c.content.notifications.enabled = False
c.content.geolocation = False
c.content.register_protocol_handler = False
c.content.javascript.clipboard = "access"

# Side-by-side browsing
# qutebrowser 3.7.0 has no in-window split view; Sway tiles separate windows.
# `,s` moves the current tab into a new window (needs at least 2 tabs).
config.bind(",s", "tab-give")
# `,S` clones the current page (with history) into a new window.
config.bind(",S", "tab-clone --window")
# `,t` pulls a tab from another window into this one (completion shows win_id/index).
config.bind(",t", "cmd-set-text -s :tab-take")
