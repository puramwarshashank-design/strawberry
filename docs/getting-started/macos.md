# Strawberry on a Mac

Strawberry runs on macOS 13 or later, on Apple Silicon or Intel. You get the
server, the HUD, the wake word, the menu bar icon, the floating strawberry and
most PC controls. Clicking buttons inside other apps (`desktop_click`) still
needs Windows, so it is switched off on a Mac.

## 1. Install the tools

If you've never run `git` on this Mac, macOS asks you to install the Xcode
Command Line Tools the first time. Accept the prompt, or run
`xcode-select --install` first.

```bash
# Homebrew, if you don't have it: https://brew.sh
brew install uv node ollama
npm install -g npm@11           # the HUD needs npm 11
npm install -g omniroute
brew install brightness          # optional: exact brightness control
```

## 2. Install Strawberry

```bash
git clone https://github.com/puramwarshashank-design/strawberry.git
cd strawberry
uv sync --extra desktop --extra voice --extra strawberry-desktop --extra browser
cd frontend && npm install && cd ..
```

Add `--group desktop-native` to the `uv sync` line only if you have Rust
installed (`brew install rustup && rustup-init`). It makes a few things faster;
everything works without it.

## 3. Models and keys

Follow steps 2 to 5 of the main README: pull `qwen3.5:2b` with Ollama, get a
free NVIDIA key, add it to OmniRoute under a combo named `strawberry-free`,
and write `~/.openjarvis/cloud-keys.env`.

On Apple Silicon you can also run local models with `mlx` instead of Ollama:
install `mlx-lm`, then run `strawberry init --force` and pick `mlx`. System RAM
is what the GPU uses, so the installer reports it as "VRAM".

## 4. Start it

Double-click **Start Strawberry.command** in Finder, or run:

```bash
.venv/bin/python -m strawberry.strawberry_desktop --open
```

The HUD opens in its own Chrome or Edge window if one of them is installed,
otherwise in your default browser. An icon appears in the menu bar and a
floating strawberry sits at the bottom right of the screen. Right-click (or
Control-click) either one for options, including **Open at login**.

## 5. Permissions macOS will ask for

| Permission | Why | Where |
|---|---|---|
| Microphone | Hearing "Strawberry" and your question | Asked on first start |
| Accessibility | Lock screen and brightness keys | System Settings > Privacy & Security > Accessibility: add Terminal (or the Python in `.venv/bin`) |
| Screen Recording | "What's on my screen" | System Settings > Privacy & Security > Screen Recording |
| Automation | Volume and Spotify/Music control | Asked the first time Strawberry uses them |

## What works differently on a Mac

| Feature | Windows | Mac |
|---|---|---|
| Offline voice | SAPI | the built-in `say` voice |
| Media keys | system-wide | Spotify or Music, whichever is open |
| Brightness | WMI | `brightness` tool, or the brightness keys |
| Start at login | Run key | a LaunchAgent in `~/Library/LaunchAgents` |
| Startup apps | read and change | read only; change them in System Settings > General > Login Items |
| Click buttons in other apps | yes | not yet |
| Strawberry's browser | Edge | Edge if installed, otherwise Chrome |

## See also

- [Full installer reference](install.md)
