
# Wayland native rendering & persistent ssh-agent
export MOZ_ENABLE_WAYLAND=1
export ELECTRON_OZONE_PLATFORM_HINT=auto
export QT_QPA_PLATFORM="wayland;xcb"
export SSH_AUTH_SOCK="$XDG_RUNTIME_DIR/ssh-agent.socket"
