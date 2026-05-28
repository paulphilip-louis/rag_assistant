import os
from abc import ABC, abstractmethod
from stormglass.weather import WeatherData
from stormglass.llm.base import LLMProvider



class MistralProvider(LLMProvider):
    @property
    def default_model(self) -> str:
        return "mistral-medium-latest"

    def __init__(self, model: str | None = None):
        super().__init__(model)
        from mistralai.client import Mistral
        api_key = os.environ.get("MISTRAL_API_KEY")
        self.client = Mistral(api_key=api_key)
    
    def generate(self, system_prompt:str, user_prompt:str)->str:
        chat_response = self.client.chat.complete(
            model = self.model,
            messages = [
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ]
        )
        return chat_response.choices[0].message.content

