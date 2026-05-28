import argparse
from stormglass.weather import WeatherClient
from stormglass.briefing import get_provider, generate_briefing
from dotenv import load_dotenv

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(prog="StormGlass", description="Meteorological briefing on-demand")
    parser.add_argument('city')
    parser.add_argument('-s', '--state', default='')
    parser.add_argument('-c', '--country', default='')
    parser.add_argument('--provider', default='anthropic', help='openai, anthropic or mistral')
    parser.add_argument('--style', default='casual', help='style of the briefing. pilot or casual')
    parser.add_argument('--model', help='model name, not neccessary')
    args = parser.parse_args()

    client = WeatherClient()
    weather_data = client.fetch(args.city, args.state, args.country)
    provider = get_provider(args.provider, args.model)
    print(generate_briefing(provider, weather_data, args.style))
