from openai.types.chat import (
    ChatCompletionAssistantMessageParam,
    ChatCompletionMessageParam,
    ChatCompletionSystemMessageParam,
    ChatCompletionUserMessageParam,
)

from app.clients.openai_client import generate_chat_response

_chat_sessions: dict[str, list[ChatCompletionMessageParam]] = {}


async def chat_with_history(session_id: str, message: str) -> str:
    messages = _chat_sessions.get(session_id, [])

    if not messages:
        system: ChatCompletionSystemMessageParam = {
            "role": "system",
            "content": "You are a helpful assistant. Answer clearly and concisely.",
        }
        messages.append(system)

    user: ChatCompletionUserMessageParam = {"role": "user", "content": message}
    messages.append(user)

    response = await generate_chat_response(messages=messages)

    assistant: ChatCompletionAssistantMessageParam = {"role": "assistant", "content": response}
    messages.append(assistant)

    _chat_sessions[session_id] = messages

    return response
