"""A scripted LLM client for tests: no network, no API key, fully predictable."""

from __future__ import annotations

from collections.abc import Sequence

from agentic.llm.base import LLMError, LLMResponse, Message, ToolSpec


class FakeLLMClient:
    """Returns pre-written responses in order and records every call it receives."""

    def __init__(self, responses: Sequence[str | LLMResponse], model: str = "fake") -> None:
        self._responses = [
            item if isinstance(item, LLMResponse) else LLMResponse(text=item, model=model)
            for item in responses
        ]
        self.calls: list[list[Message]] = []

    def complete(
        self, messages: Sequence[Message], tools: Sequence[ToolSpec] | None = None
    ) -> LLMResponse:
        self.calls.append(list(messages))
        if not self._responses:
            raise LLMError("FakeLLMClient has no more scripted responses")
        return self._responses.pop(0)
