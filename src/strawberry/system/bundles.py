"""Bundle dataclasses that group cohesive subsystems of StrawberrySystem."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from strawberry.agents._stubs import BaseAgent
    from strawberry.agents.executor import AgentExecutor
    from strawberry.agents.manager import AgentManager
    from strawberry.agents.scheduler import AgentScheduler
    from strawberry.scheduler.scheduler import TaskScheduler
    from strawberry.scheduler.store import SchedulerStore
    from strawberry.security.audit import AuditLogger
    from strawberry.security.boundary import BoundaryGuard
    from strawberry.security.capabilities import CapabilityPolicy
    from strawberry.telemetry.gpu_monitor import GpuMonitor
    from strawberry.telemetry.store import TelemetryStore
    from strawberry.traces.collector import TraceCollector
    from strawberry.traces.store import TraceStore


@dataclass
class SecurityContext:
    """Security policy, audit, and boundary enforcement."""

    capability_policy: Optional[CapabilityPolicy] = None
    audit_logger: Optional[AuditLogger] = None
    boundary_guard: Optional[BoundaryGuard] = None
    rate_limiter: Optional[Any] = None


@dataclass
class Observability:
    """Telemetry, traces, and hardware monitoring."""

    telemetry_store: Optional[TelemetryStore] = None
    trace_store: Optional[TraceStore] = None
    trace_collector: Optional[TraceCollector] = None
    gpu_monitor: Optional[GpuMonitor] = None


@dataclass
class AgentRuntime:
    """Active agent and agent lifecycle managers."""

    agent: Optional[BaseAgent] = None
    agent_name: str = ""
    manager: Optional[AgentManager] = None
    scheduler: Optional[AgentScheduler] = None
    executor: Optional[AgentExecutor] = None


@dataclass
class Scheduling:
    """Task scheduler and its persistent store."""

    store: Optional[SchedulerStore] = None
    runner: Optional[TaskScheduler] = None
