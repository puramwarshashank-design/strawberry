#!/usr/bin/env bash
# strawberry-wrapper.sh — symlinked to ~/.local/bin/strawberry.
# Activates the managed venv and execs the real strawberry CLI.

OPENJARVIS_HOME="${OPENJARVIS_HOME:-$HOME/.openjarvis}"
VENV="$OPENJARVIS_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "strawberry: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://codeWithNitish01.github.io/OpenUltron/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/strawberry" "$@"
