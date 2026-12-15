"""Tests for speech configuration."""

from strawberry.core.config import SpeechConfig, StrawberryConfig


def test_speech_config_defaults():
    cfg = SpeechConfig()
    assert cfg.backend == "auto"
    assert cfg.model == "base"
    assert cfg.language == ""
    assert cfg.device == "auto"
    assert cfg.compute_type == "float16"


def test_strawberry_config_has_speech():
    cfg = StrawberryConfig()
    assert hasattr(cfg, "speech")
    assert isinstance(cfg.speech, SpeechConfig)
    assert cfg.speech.backend == "auto"


def test_strawberry_system_has_speech_backend():
    """StrawberrySystem has a speech_backend attribute."""
    from strawberry.system import StrawberrySystem

    assert "speech_backend" in StrawberrySystem.__dataclass_fields__
