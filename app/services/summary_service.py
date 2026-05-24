from openai.types.chat import ChatCompletionMessageParam

from app.clients.openai_client import generate_chat_response


async def summarize_text(text: str) -> str:
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": "Summarize the following text clearly and concisely."},
        {"role": "user", "content": text},
    ]
    response = await generate_chat_response(messages=messages)
    if not response:
        raise RuntimeError("OpenAI returned an empty summary.")
    return response
