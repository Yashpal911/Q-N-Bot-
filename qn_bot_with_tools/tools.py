from langchain.tools import tool
from langchain_nimble import NimbleSearchTool
import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)


weather_api = os.getenv('weather_api_key')


search = NimbleSearchTool(
    k=2,
    deep_search=True,
    parsing_type="markdown"
)


@tool
def google_search(query: str) -> str:
    """
    Search the web for information.

    Args:
        query: The search query or topic.
    """
    response = search.invoke(query)
    return str(response)

@tool
def weather_tool(city: str) -> str:
    """
    Get weather information for a specific city.

    Use this tool whenever the user asks about:
    - Temperature
    - Current weather
    - Weather conditions
    - Weather updates
    - Forecasts

    Args:
        city: Name of the city.
    """

    api_req = requests.get(f'https://api.weatherapi.com/v1/current.json?key={weather_api}&q={city}')


    if api_req.status_code == 200:
        return api_req.json()
    return f"Unable to find detials for this {city}"

all_tools = [google_search, weather_tool]