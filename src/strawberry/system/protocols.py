"""Structural protocols for substituting fakes in place of StrawberrySystem."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional, Protocol

if TYPE_CHECKING:
    from strawberry.core.config import StrawberryConfig
    from strawberry.core.events import EventBus
    from strawberry.engine._stubs import InferenceEngine
    from strawberry.security.capabilities import CapabilityPolicy
    from strawberry.sessions.session import SessionStore
    from strawberry.tools._stubs import BaseTool
    from strawberry.tools.storage._stubs import MemoryBackend
    from strawberry.traces.collector import TraceCollector
    from strawberry.traces.store import TraceStore


class OrchestratorDeps(Protocol):
    """Minimum surface of StrawberrySystem that QueryOrchestrator depends on.

    Tests can satisfy this with a lightweight class — no need to construct
    the full StrawberrySystem dataclass or materialize every subsystem.
    """

    config: StrawberryConfig
    bus: EventBus
    engine: InferenceEngine
    engine_key: str
    model: str
    agent_name: str
    tools: List[BaseTool]
    memory_backend: Optional[MemoryBackend]
    capability_policy: Optional[CapabilityPolicy]
    rate_limiter: Optional[Any]
    session_store: Optional[SessionStore]
    trace_store: Optional[TraceStore]
    trace_collector: Optional[TraceCollector]  # written by _run_agent

    # Optional attribute (getattr with default) — declared for type clarity.
    _skill_few_shot_examples: Any
