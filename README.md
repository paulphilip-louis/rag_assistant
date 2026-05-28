# Stormglass: Get weather briefing

Small project that returns the current weather in a given location as a meteorological briefing. Two styles available: "pilot" (for aviation enthusiasts), and "casual" (for amateurs and to choose what clothes to wear)

# Project structure
```
stormglass/
├── README.md
├── pyproject.toml
├── .gitignore
├── stormglass/
│   ├── cli.py
│   ├── weather.py # weather API call and data structure
│   ├── briefing.py # generate briefing functions
│   └── llm/ # LLM providers
│       ├── __init__.py
│       ├── base.py
│       ├── anthropic.py
│       ├── openai.py
│       └── mistral.py
└── tests/
    └── test_stormglass.py
```

# Initialization

1. Copy .env.example to your .env file and fill with the API keys you'll need
2. Make sure ```uv``` is installed
3. Synchronize the environment
```uv sync```
4. Activate it
```source .venv/bin/activate```
5. Wrap the library as a package
```uv pip install -e .```
6. Run it !
```stormglass London```

Parameters:
```stormglass [city] -s [state] -c [country] --provider [provider name, e.g mistral] --style ["pilot" or "casual"] --model [model name]```
