"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from strawberry.evals.backends.external.hermes_agent import HermesBackend
from strawberry.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
