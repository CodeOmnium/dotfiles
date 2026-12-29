# Dark theme matching foot & rofi (#111318 / #5294e2)
export FZF_DEFAULT_OPTS="--height=45% --layout=reverse --border=rounded --margin=1,0 --color=bg+:#1a1e26,bg:#111318,fg:#e6eaf2,fg+:#ffffff,hl:#5294e2,hl+:#5294e2,info:#7f8899,prompt:#5294e2,pointer:#5294e2,marker:#98c379,spinner:#5294e2,border:#262c38"

# Use fd for faster, .gitignore-aware file & directory searches
if command -v fd >/dev/null 2>&1; then
  export FZF_DEFAULT_COMMAND='fd --type f --hidden --follow --exclude .git'
  export FZF_CTRL_T_COMMAND="$FZF_DEFAULT_COMMAND"
  export FZF_ALT_C_COMMAND='fd --type d --hidden --follow --exclude .git'
fi

# Wire fzf (Ctrl+R, Ctrl+T, Alt+C) and zoxide (z, zi) into zsh
source <(fzf --zsh)
eval "$(zoxide init zsh)"
