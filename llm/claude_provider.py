from anthropic import Anthropic

from config import (
    CLAUDE_API_KEY,
    MODEL_NAME
)

from llm.base import BaseLLM


class ClaudeProvider(BaseLLM):

    def __init__(self):

        self.client = Anthropic(
            api_key=CLAUDE_API_KEY
        )

    def generate(
        self,
        prompt: str
    ) -> str:

        response = self.client.messages.create(

            model=MODEL_NAME,

            max_tokens=1000,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text