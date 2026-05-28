import os
from abc import ABC, abstractmethod
from stormglass.weather import WeatherData
from stormglass.llm.base import LLMProvider


class AnthropicProvider(LLMProvider):
    @property
    def default_model(self) -> str:
        return "claude-sonnet-4-20250514"

    def __init__(self, model: str | None = None):
        super().__init__(model)
        import anthropic
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        self.client = anthropic.Anthropic(api_key=api_key)

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
        )
        return message.content[0].text
