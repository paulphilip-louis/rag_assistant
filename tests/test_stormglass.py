# File written with Claude Opus 4.6


import pytest
from unittest.mock import MagicMock

from stormglass.weather import WeatherClient, WeatherData
from stormglass.briefing import get_provider, generate_briefing, SYSTEM_PROMPTS
from stormglass.llm.base import LLMProvider


# --- Fixtures ---

@pytest.fixture
def mock_api_response():
    return {
        "lat": 48.86,
        "lon": 2.35,
        "current": {
            "dt": 1779969211,
            "temp": 293.15,       # exactly 20°C
            "feels_like": 291.15, # exactly 18°C
            "pressure": 1013,
            "humidity": 67,
            "dew_point": 286.15,  # exactly 13°C
            "wind_speed": 5.0,
            "wind_deg": 220,
            "clouds": 75,
            "visibility": 10000,
            "weather": [{"main": "Clouds", "description": "broken clouds"}],
        },
    }


@pytest.fixture
def sample_weather():
    return WeatherData(
        city="Paris", state="", country="FR",
        lat=48.86, lon=2.35, time=1779969211,
        temp=20.0, feels=18.0, windspd=5.0, winddir=220,
        pressure=1013, humidity=67, dew=13.0,
        weather="Clouds", clouds=75, visibility=10000,
    )


# --- WeatherData tests ---

class TestWeatherData:
    def test_wind_knots_conversion(self, sample_weather):
        expected = 5.0 / 1.852
        assert abs(sample_weather.wind_knots - expected) < 0.01

    def test_format_briefing_contains_key_fields(self, sample_weather):
        text = sample_weather.format_briefing()
        assert "Paris" in text
        assert "20.0°C" in text
        assert "1013 hPa" in text
        assert "220°" in text
        assert "10.00km" in text


# --- WeatherClient.parse tests ---

class TestWeatherClientParse:
    def test_parse_converts_kelvin_to_celsius(self, mock_api_response):
        result = WeatherClient.parse(mock_api_response, "Paris", "", "FR")
        assert abs(result.temp - 20.0) < 0.01
        assert abs(result.feels - 18.0) < 0.01
        assert abs(result.dew - 13.0) < 0.01

    def test_parse_preserves_raw_fields(self, mock_api_response):
        result = WeatherClient.parse(mock_api_response, "Paris", "", "FR")
        assert result.city == "Paris"
        assert result.country == "FR"
        assert result.lat == 48.86
        assert result.pressure == 1013
        assert result.windspd == 5.0
        assert result.clouds == 75

    def test_parse_missing_field_raises(self):
        bad_response = {"lat": 0, "lon": 0, "current": {"temp": 300}}
        with pytest.raises(KeyError):
            WeatherClient.parse(bad_response, "X", "", "")


# --- LLM factory tests ---

class TestLLMFactory:
    def test_get_valid_providers(self):
        for name in ("openai", "anthropic", "mistral"):
            provider = get_provider(name)
            assert isinstance(provider, LLMProvider)

    def test_get_unknown_provider_raises(self):
        with pytest.raises(ValueError, match="Unknown provider"):
            get_provider("banana")


# --- Briefing generation tests ---

class TestBriefingGeneration:
    def test_generate_calls_provider_with_correct_prompts(self, sample_weather):
        mock_provider = MagicMock(spec=LLMProvider)
        mock_provider.generate.return_value = "Mock briefing."

        result = generate_briefing(mock_provider, sample_weather, "pilot")

        assert result == "Mock briefing."
        mock_provider.generate.assert_called_once()
        args = mock_provider.generate.call_args[0]
        assert args[0] == SYSTEM_PROMPTS["pilot"]  # system prompt
        assert "Paris" in args[1]                    # user prompt contains weather

    def test_unknown_style_falls_back_to_casual(self, sample_weather):
        mock_provider = MagicMock(spec=LLMProvider)
        mock_provider.generate.return_value = "Casual fallback."

        generate_briefing(mock_provider, sample_weather, "alien_style")

        args = mock_provider.generate.call_args[0]
        assert args[0] == SYSTEM_PROMPTS["casual"]

    def test_all_styles_produce_output(self, sample_weather):
        mock_provider = MagicMock(spec=LLMProvider)
        mock_provider.generate.return_value = "Output."

        for style in SYSTEM_PROMPTS:
            result = generate_briefing(mock_provider, sample_weather, style)
            assert result == "Output."