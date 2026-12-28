"""Package-neutral configuration for a sandbox-agent relay."""

from __future__ import annotations

from pathlib import PurePosixPath
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator


class RelayConfig(BaseModel):
    """Configuration shared by the agent and environment wrappers."""

    model_config = ConfigDict(extra="forbid")

    declared_models: tuple[str, ...] = Field(min_length=1)
    # The name an agent is told in place of its own declared model, by that model. The
    # agent's phase then admits the shown name alone, the call goes upstream under the
    # declared one, and what the agent is answered names the shown one. Records and the
    # verifier's phase keep the declared names. When it names any model, every agent of the
    # job needs an entry; a model may map to itself.
    presented_models: dict[str, str] = Field(default_factory=dict)
    port: int = Field(default=13131, ge=1, le=65535)
    polling_interval: float | None = Field(default=None, gt=0)
    tools: Literal["any", "bridged-only"] = "any"
    verifier_tools: Literal["any", "bridged-only"] | None = None
    permitted_tool_names: tuple[str, ...] = ()
    permitted_tool_prefixes: tuple[str, ...] = ()
    allowed_betas: tuple[str, ...] | None = None
    verifier_allowed_betas: tuple[str, ...] | None = None
    max_request_bytes: int = Field(default=32 * 1024 * 1024, gt=0)
    max_calls: int = Field(default=10_000, gt=0)
    max_recorded_bytes: int = Field(default=2 * 1024 * 1024 * 1024, gt=0)
    conversation_path: PurePosixPath = PurePosixPath(
        "/tests/sandbox-agent-proxy/conversation.json"
    )

    @model_validator(mode="after")
    def _presented_models_rename_declared_ones(self) -> Self:
        for declared, shown in self.presented_models.items():
            if declared not in self.declared_models:
                raise ValueError(f"presented_models: {declared!r} is not declared")
            prefix, _, name = shown.rpartition("/")
            if not name or prefix != declared.rpartition("/")[0]:
                raise ValueError(
                    f"presented_models: {shown!r} may differ from {declared!r} only "
                    "in its last segment"
                )
        return self
