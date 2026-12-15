"""Provider-agnostic interface to language models.

Agents only talk to models through LLMClient, so the rest of the code never
depends on a specific provider and can be tested without network access.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any, Literal, Protocol

MessageRole = Literal["system", "user", "assistant"]


@dataclass(frozen=True)
class Message:
    """One turn of the conversation sent to the model."""

    role: MessageRole
    content: str


@dataclass(frozen=True)
class ToolSpec:
    """A tool the model may ask to use, described with a JSON schema."""

    name: str
    description: str
    input_schema: dict[str, Any]


@dataclass(frozen=True)
class ToolCall:
    """A request from the model to use one tool with some arguments."""

    name: str
    arguments: dict[str, Any]


@dataclass(frozen=True)
class Usage:
    """Tokens spent in one call, used later to track cost."""

    input_tokens: int = 0
    output_tokens: int = 0

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens


@dataclass(frozen=True)
class LLMResponse:
    """What every client returns, whatever the provider."""

    text: str
    tool_calls: tuple[ToolCall, ...] = ()
    usage: Usage = field(default_factory=Usage)
    model: str = ""


class LLMError(Exception):
    """A model call failed: network, authentication, rate limit or bad response."""


class LLMClient(Protocol):
    """Anything that can complete a conversation. Every provider implements this."""

    def complete(
        self, messages: Sequence[Message], tools: Sequence[ToolSpec] | None = None
    ) -> LLMResponse: ...
