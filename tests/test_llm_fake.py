import pytest

from agentic.llm import FakeLLMClient, LLMClient, LLMError, LLMResponse, Message, ToolCall, Usage


def ask(client: LLMClient, question: str) -> str:
    """Any code that needs a model receives an LLMClient, never a specific provider."""
    return client.complete([Message(role="user", content=question)]).text


def test_fake_returns_scripted_answers_in_order() -> None:
    client = FakeLLMClient(["hola", "adiós"])
    assert ask(client, "first") == "hola"
    assert ask(client, "second") == "adiós"


def test_fake_records_every_call() -> None:
    client = FakeLLMClient(["ok"])
    ask(client, "plan this issue")
    assert client.calls == [[Message(role="user", content="plan this issue")]]


def test_fake_raises_when_out_of_answers() -> None:
    client = FakeLLMClient([])
    with pytest.raises(LLMError, match="no more scripted responses"):
        ask(client, "anything")


def test_fake_can_return_tool_calls_and_usage() -> None:
    scripted = LLMResponse(
        text="",
        tool_calls=(ToolCall(name="add_label", arguments={"label": "bug"}),),
        usage=Usage(input_tokens=10, output_tokens=5),
    )
    client = FakeLLMClient([scripted])
    response = client.complete([Message(role="user", content="label it")])
    assert response.tool_calls[0].name == "add_label"
    assert response.usage.total_tokens == 15
