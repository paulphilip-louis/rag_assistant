import os
from abc import ABC, abstractmethod
from stormglass.weather import WeatherData


class LLMProvider(ABC):

    def __init__(self, model: str | None = None):
        self.model = model or self.default_model

    @property
    @abstractmethod
    def default_model(self) -> str:
        ...

    @abstractmethod
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        ...
