import os
from dotenv import load_dotenv
import requests
from dataclasses import dataclass
import datetime as dt

def url_by_coord(api_key, lat, lon):
    return f"https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude=hourly,daily&appid={api_key}"

def url_by_name(api_key, city, state="", country="", limit=5):
    return f"http://api.openweathermap.org/geo/1.0/direct?q={city},{state},{country}&limit={limit}&appid={api_key}"

@dataclass
class WeatherData:
    city:str
    state:str
    country:str
    lat: float
    lon: float
    time: float
    temp:float
    feels:float
    windspd:float
    winddir:float
    pressure:float
    humidity:float
    dew:float
    weather:str
    clouds:int
    visibility:int

    @property
    def wind_knots(self):
        return self.windspd/1.852

    def format_briefing(self,):
        return f"Location: {self.city}, {self.state}, {self.country}. Coordinates: {self.lat:.2f}°N, {self.lon:.2f}°E\n"\
        f"Weather: {self.weather}\n"\
        f"Temperature: {self.temp:.1f}°C (feels like: {self.feels:.1f}°C)\n"\
        f"Pressure: {self.pressure} hPa \n"\
        f"Wind: {self.wind_knots:.2f}knots. Direction: {self.winddir}°\n"\
        f"Humidity: {self.humidity}. Dew point: {self.dew:.1f}\n"\
        f"Clouds: {self.clouds}%. Visibility: {self.visibility/1000:.2f}km"
        

class WeatherClient:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("OPENWEATHER_API")
        if not self.api_key:
            raise ValueError("No API key provided and OPENWEATHER_API not set")
    
    def _get_coordinates(self, city:str, state:str="", country:str=""):
        url = url_by_name(self.api_key, city, state,  country)
        response = requests.get(url)
        if response.status_code!=200:
            raise ConnectionError(response.status_code)
        
        return response.json()[0]["lat"], response.json()[0]["lon"]
        
    def fetch(self, city:str, state:str="", country:str=""):
        lat, lon = self._get_coordinates(city, state, country)
        url = url_by_coord(self.api_key, lat, lon)
        response = requests.get(url)
        if response.status_code!=200:
            raise ConnectionError(response.status_code)
        self.data = self.parse(response.json(), city, state, country)
        return self.data
    
    @staticmethod
    def parse(content, city, state, country):
        current = content['current']
        data = WeatherData(
            city=city,
            state=state,
            country=country,
            lat=content["lat"],
            lon=content["lon"],
            time=current["dt"],
            temp=current['temp'] - 273.15,
            feels=current['feels_like'] - 273.15,
            windspd=current['wind_speed'],
            winddir=current['wind_deg'],
            pressure=current['pressure'],
            humidity=current['humidity'],
            dew=current["dew_point"] - 273.15,
            weather=current["weather"][0]["main"],
            clouds=current['clouds'],
            visibility=current['visibility']
        )
        return data
 