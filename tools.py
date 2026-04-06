import requests
import os
from dotenv import load_dotenv

load_dotenv()

def serp_tool(query):
    api_key = os.getenv("SERP_API_KEY")

    url = "https://serpapi.com/search.json"

    params = {
        "q": query,
        "api_key": api_key,
        "engine": "google"
    }

    try:
        res = requests.get(url, params=params, timeout=10)
        data = res.json()

        if "organic_results" in data:
            results = data["organic_results"][:3]
            snippets = [r.get("snippet", "") for r in results if "snippet" in r]
            return " ".join(snippets)

        return ""

    except Exception as e:
        print("SerpAPI error:", e)
        return ""