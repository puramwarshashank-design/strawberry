"""Learning primitive -- router policies, reward functions, learning."""

from __future__ import annotations

from strawberry.learning._stubs import (
    QueryAnalyzer,
    RewardFunction,
    RouterPolicy,
    RoutingContext,
)
from strawberry.learning.agents.agent_evolver import AgentConfigEvolver
from strawberry.learning.learning_orchestrator import LearningOrchestrator
from strawberry.learning.optimize.llm_optimizer import LLMOptimizer
from strawberry.learning.optimize.optimizer import OptimizationEngine
from strawberry.learning.optimize.store import OptimizationStore
from strawberry.learning.routing.complexity import (
    ComplexityQueryAnalyzer,
    score_complexity,
)
from strawberry.learning.routing.heuristic_reward import HeuristicRewardFunction
from strawberry.learning.routing.router import (
    HeuristicRouter,
    build_routing_context,
)
from strawberry.learning.training.data import TrainingDataMiner
from strawberry.learning.training.lora import HAS_TORCH, LoRATrainer, LoRATrainingConfig


def ensure_registered() -> None:
    """Ensure all learning policies are registered in RouterPolicyRegistry."""
    from strawberry.learning.routing.heuristic_policy import (
        ensure_registered as _reg_heuristic,
    )

    _reg_heuristic()

    from strawberry.learning.routing.learned_router import (
        ensure_registered as _reg_learned,
    )

    _reg_learned()

    # Intelligence training (optional deps)
    try:
        import strawberry.learning.intelligence  # noqa: F401
    except ImportError:
        pass

    # Orchestrator-specific training (optional deps)
    try:
        import strawberry.learning.intelligence.orchestrator  # noqa: F401
    except ImportError:
        pass

    # Agent optimizers (optional deps)
    try:
        import strawberry.learning.agents.dspy_optimizer  # noqa: F401
    except ImportError:
        pass
    try:
        import strawberry.learning.agents.gepa_optimizer  # noqa: F401
    except ImportError:
        pass
    try:
        import strawberry.learning.agents.ace_optimizer  # noqa: F401
    except ImportError:
        pass


__all__ = [
    "AgentConfigEvolver",
    "ComplexityQueryAnalyzer",
    "HAS_TORCH",
    "HeuristicRewardFunction",
    "HeuristicRouter",
    "LLMOptimizer",
    "LearningOrchestrator",
    "LoRATrainer",
    "LoRATrainingConfig",
    "OptimizationEngine",
    "OptimizationStore",
    "QueryAnalyzer",
    "RewardFunction",
    "RouterPolicy",
    "RoutingContext",
    "TrainingDataMiner",
    "build_routing_context",
    "ensure_registered",
    "score_complexity",
]
