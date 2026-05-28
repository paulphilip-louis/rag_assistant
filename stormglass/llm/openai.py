import os
from abc import ABC, abstractmethod
from stormglass.weather import WeatherData
from stormglass.llm.base import LLMProvider


class OpenAIProvider(LLMProvider):

    @property
    def default_model(self) -> str:
        return "gpt-4o-mini"

    def __init__(self, model: str | None = None):
        super().__init__(model)
        from openai import OpenAI
        api_key = os.environ.get("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key)

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.output_text
