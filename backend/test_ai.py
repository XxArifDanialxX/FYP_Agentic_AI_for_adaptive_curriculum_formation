import os
from pathlib import Path
from google import genai
from tavily import TavilyClient
from utils.env_loader import load_dotenv_files

_BACKEND_DIR = Path(__file__).resolve().parent
load_dotenv_files(_BACKEND_DIR / ".env", _BACKEND_DIR.parent / ".env")

# Read keys from the environment (GEMINI_API_KEY, TAVILY_API_KEY)
GENAI_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_KEY = os.getenv("TAVILY_API_KEY")

def test():
    print("--- 1. Testing Gemini Brain ---")
    try:
        if not GENAI_KEY:
            raise RuntimeError("GEMINI_API_KEY not set")
        client = genai.Client(api_key=GENAI_KEY)
        res = client.models.generate_content(model="gemini-2.5-flash", contents="Hi")
        print(f"Gemini Success: {res.text}")
    except Exception as e:
        print(f"Gemini FAILED: {e}")

    print("\n--- 2. Testing Tavily Researcher ---")
    try:
        if not TAVILY_KEY:
            raise RuntimeError("TAVILY_API_KEY not set")
        tavily = TavilyClient(api_key=TAVILY_KEY)
        res = tavily.search(query="Top jobs in Malaysia 2026")
        print(f"Tavily Success: Found {len(res['results'])} results")
    except Exception as e:
        print(f"Tavily FAILED: {e}")

if __name__ == "__main__":
    test()
