import os
from dotenv import load_dotenv
from smolagents import OpenAIServerModel

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
MODEL_ID = os.getenv("MODEL_ID", "gpt-4o-mini")


def check_api_keys() -> None:
    """Stop early with a clear message when a key is missing."""
    keys = {"SERP_API_KEY": SERP_API_KEY, "OPENAI_API_KEY": OPENAI_API_KEY}
    missing = [name for name, value in keys.items() if not value or value.startswith(("your-", "xxx"))]
    if missing:
        raise SystemExit(f"Missing API key(s) in .env: {', '.join(missing)}")


def get_model() -> OpenAIServerModel:
    check_api_keys()
    return OpenAIServerModel(
        model_id=MODEL_ID,
        api_base=OPENAI_API_BASE,
        api_key=OPENAI_API_KEY,
    )
