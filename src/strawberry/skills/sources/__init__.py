"""Skill source resolvers — Hermes, OpenClaw, generic GitHub."""

from strawberry.skills.sources.base import ResolvedSkill, SourceResolver
from strawberry.skills.sources.github import GitHubResolver
from strawberry.skills.sources.hermes import HERMES_REPO_URL, HermesResolver
from strawberry.skills.sources.openclaw import OPENCLAW_REPO_URL, OpenClawResolver

__all__ = [
    "GitHubResolver",
    "HERMES_REPO_URL",
    "HermesResolver",
    "OPENCLAW_REPO_URL",
    "OpenClawResolver",
    "ResolvedSkill",
    "SourceResolver",
]
