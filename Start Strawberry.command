#!/bin/bash
# macOS: double-click in Finder to open Strawberry in its own window. Starts the background
# app first if it is not running (menu bar icon + floating strawberry; right-click either
# for options). The first run asks for Microphone access; allow it.
cd "$(dirname "$0")" || exit 1
nohup .venv/bin/python -m strawberry.strawberry_desktop --open >/dev/null 2>&1 &
