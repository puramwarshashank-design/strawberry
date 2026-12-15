"""macOS versions of Strawberry's PC controls.

Each helper does on a Mac what the Windows code in pc_control.py and
assistant_tools.py does with Win32 calls: media and volume, brightness, lock,
power, clipboard, opening apps and files, and start-at-login.

Keystrokes sent through System Events (lock screen, brightness keys) need
Strawberry's terminal or Python to be allowed under System Settings > Privacy &
Security > Accessibility. Every command here is a fixed argument list with no
shell, and nothing the model says is passed through unchecked: app names are
matched against installed .app bundles first.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

IS_MAC = sys.platform == "darwin"

# Apps that would stop the Mac or Strawberry itself if closed.
PROTECTED = {
    "finder",
    "dock",
    "systemuiserver",
    "windowserver",
    "loginwindow",
    "controlcenter",
    "kernel_task",
    "launchd",
    "python",
    "python3",
    "node",
    "uv",
    "ollama",
    "strawberry",
}

ALIASES = {
    "chrome": "Google Chrome",
    "google chrome": "Google Chrome",
    "safari": "Safari",
    "edge": "Microsoft Edge",
    "firefox": "Firefox",
    "notes": "Notes",
    "notepad": "TextEdit",
    "textedit": "TextEdit",
    "calculator": "Calculator",
    "calc": "Calculator",
    "finder": "Finder",
    "file explorer": "Finder",
    "explorer": "Finder",
    "files": "Finder",
    "settings": "System Settings",
    "system settings": "System Settings",
    "task manager": "Activity Monitor",
    "activity monitor": "Activity Monitor",
    "terminal": "Terminal",
    "vs code": "Visual Studio Code",
    "vscode": "Visual Studio Code",
    "visual studio code": "Visual Studio Code",
    "music": "Music",
    "spotify": "Spotify",
    "mail": "Mail",
    "calendar": "Calendar",
    "messages": "Messages",
    "facetime": "FaceTime",
    "photos": "Photos",
}

_APP_DIRS = [
    Path("/Applications"),
    Path("/System/Applications"),
    Path("/System/Applications/Utilities"),
    Path("/Applications/Utilities"),
    Path.home() / "Applications",
]


def _run(args: list[str], timeout: float = 10) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True, timeout=timeout)  # noqa: S603


def osascript(script: str, timeout: float = 10) -> subprocess.CompletedProcess:
    return _run(["osascript", "-e", script], timeout)


# -- apps ------------------------------------------------------------------------


def installed_apps() -> dict[str, Path]:
    """Installed .app bundles by lower-case name."""
    found: dict[str, Path] = {}
    for root in _APP_DIRS:
        if root.is_dir():
            for app in root.glob("*.app"):
                found.setdefault(app.stem.lower(), app)
    return found


def open_app(name: str) -> str | None:
    """Open an installed app by name; returns its name, or None if not found."""
    key = name.lower().strip()
    apps = installed_apps()
    wanted = ALIASES.get(key, name).lower()
    hit = (
        apps.get(wanted)
        or apps.get(key)
        or next((p for n, p in apps.items() if key in n), None)
    )
    if hit is None:
        return None
    _run(["open", "-a", str(hit)])
    return hit.stem


def open_path(path: str) -> None:
    _run(["open", path])


# -- media and sound -------------------------------------------------------------


def _volume() -> int:
    r = osascript("output volume of (get volume settings)")
    try:
        return int(r.stdout.strip())
    except ValueError:
        return 50


def set_volume(level: int) -> None:
    osascript(f"set volume output volume {max(0, min(int(level), 100))}")


def media(action: str) -> str:
    if action == "set_volume":
        raise ValueError("use set_volume()")
    if action in ("volume_up", "volume_down"):
        set_volume(_volume() + (10 if action == "volume_up" else -10))
        return f"Volume {'up' if action == 'volume_up' else 'down'} 10%."
    if action == "mute":
        osascript("set volume output muted not (output muted of (get volume settings))")
        return "Done: mute."
    verbs = {
        "play_pause": "playpause",
        "next": "next track",
        "previous": "previous track",
        "stop": "pause",
    }
    if action not in verbs:
        return f"Unknown media action {action}."
    # macOS has no scriptable system-wide media key; drive whichever player is open.
    for player in ("Spotify", "Music"):
        running = (
            osascript(f'application "{player}" is running').stdout.strip() == "true"
        )
        if running:
            osascript(f'tell application "{player}" to {verbs[action]}')
            return f"Done: {action.replace('_', ' ')} in {player}."
    return "No music player is open (Spotify or Music)."


# -- screen, lock, power -----------------------------------------------------------


def set_brightness(level: int) -> bool:
    level = max(0, min(int(level), 100))
    tool = shutil.which("brightness")  # `brew install brightness`
    if tool:
        return _run([tool, f"{level / 100:.2f}"]).returncode == 0
    # No tool: press the brightness keys (16 steps) through System Events.
    down = osascript(
        'tell application "System Events" to repeat 16 times\nkey code 145\nend repeat'
    )
    if down.returncode != 0:
        return False
    steps = round(level / 100 * 16)
    if steps:
        osascript(
            'tell application "System Events" to repeat '
            f"{steps} times\nkey code 144\nend repeat"
        )
    return True


def lock() -> None:
    r = osascript(
        'tell application "System Events" to keystroke "q" '
        "using {control down, command down}"
    )
    if r.returncode != 0:  # no Accessibility permission: sleeping the display locks too
        _run(["pmset", "displaysleepnow"])


def power(action: str) -> None:
    if action == "sleep":
        _run(["pmset", "sleepnow"])
    elif action == "restart":
        osascript('tell application "System Events" to restart')
    elif action == "shut down":
        osascript('tell application "System Events" to shut down')


def clipboard() -> str:
    return (_run(["pbpaste"]).stdout or "").strip()


def temp_dirs() -> list[Path]:
    import tempfile

    return [
        Path(tempfile.gettempdir()),
        Path.home() / "Library" / "Caches" / "TemporaryItems",
    ]


# -- start at login ----------------------------------------------------------------

AGENT = Path.home() / "Library" / "LaunchAgents" / "com.strawberry.desktop.plist"


def set_login_item(on: bool, python: str) -> None:
    import plistlib

    if not on:
        AGENT.unlink(missing_ok=True)
        return
    AGENT.parent.mkdir(parents=True, exist_ok=True)
    with AGENT.open("wb") as f:
        plistlib.dump(
            {
                "Label": "com.strawberry.desktop",
                "ProgramArguments": [python, "-m", "strawberry.strawberry_desktop"],
                "RunAtLoad": True,
                "ProcessType": "Interactive",
            },
            f,
        )


def login_item_on() -> bool:
    return AGENT.exists()
