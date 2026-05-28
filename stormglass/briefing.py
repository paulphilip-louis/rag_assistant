from stormglass.llm import anthropic
from stormglass.llm import mistral
from stormglass.weather import WeatherData
from stormglass.llm import openai
from stormglass.llm.base import LLMProvider

PROVIDERS: dict[str, type[LLMProvider]] = {
    "openai": openai.OpenAIProvider,
    "anthropic": anthropic.AnthropicProvider,
    "mistral": mistral.MistralProvider
}

SYSTEM_PROMPTS: dict[str, str] = {
    "pilot":"Use the following meteorological data to write a brief report for a professional pilot who will land there. Stay concise. Structure your briefing with sections: SYNOPTIC OVERVIEW, WIND ANALYSIS, HAZARD ASSESSMENT. Use aviation terminology (QNH, ceiling, knots).",
    "casual":"Use the following meteorological data to write a brief weather journal for an amateur looking to know what weather to expect, and what to wear accordingly. Structure your briefing with sections: GENERAL, DETAILS, DRESSING SUGGESTIONS",
}

def get_provider(name: str, model: str | None = None) -> LLMProvider:
    provider_cls = PROVIDERS.get(name.lower())
    if provider_cls is None:
        raise ValueError(f"Unknown provider '{name}'. Available: {', '.join(PROVIDERS)}")
    return provider_cls(model=model)

def generate_briefing(provider:LLMProvider, weather_data:WeatherData, role:str):
    system_prompt = SYSTEM_PROMPTS.get(role, SYSTEM_PROMPTS["casual"])
    user_prompt = weather_data.format_briefing()
    return provider.generate(system_prompt, user_prompt)