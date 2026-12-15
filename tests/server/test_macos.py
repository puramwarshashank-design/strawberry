"""macOS PC controls: commands are built right, without running them."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from strawberry.server import macos


@pytest.fixture
def calls(monkeypatch):
    ran: list[list[str]] = []

    def fake_run(args, timeout=10):
        ran.append(args)
        out = "false" if "is running" in " ".join(args) else "40"
        return subprocess.CompletedProcess(args, 0, stdout=out, stderr="")

    monkeypatch.setattr(macos, "_run", fake_run)
    return ran


def test_open_app_uses_alias_and_installed_bundle(monkeypatch, calls) -> None:
    apps = {"google chrome": Path("/Applications/Google Chrome.app")}
    monkeypatch.setattr(macos, "installed_apps", lambda: apps)
    assert macos.open_app("chrome") == "Google Chrome"
    assert calls[-1] == ["open", "-a", "/Applications/Google Chrome.app"]


def test_open_app_unknown_returns_none(monkeypatch, calls) -> None:
    monkeypatch.setattr(macos, "installed_apps", dict)
    assert macos.open_app("nonexistent thing") is None
    assert calls == []


def test_volume_up_reads_then_sets(calls) -> None:
    assert macos.media("volume_up") == "Volume up 10%."
    assert calls[-1] == ["osascript", "-e", "set volume output volume 50"]


def test_play_pause_without_player(calls) -> None:
    assert macos.media("play_pause").startswith("No music player")


def test_login_item_round_trip(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(macos, "AGENT", tmp_path / "com.strawberry.desktop.plist")
    macos.set_login_item(True, "/x/python")
    assert macos.login_item_on()
    macos.set_login_item(False, "/x/python")
    assert not macos.login_item_on()
