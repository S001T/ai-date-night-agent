import os

from dotenv import load_dotenv

load_dotenv()

CLAUDE_API_KEY = os.getenv(
    "CLAUDE_API_KEY"
)

MODEL_NAME = "claude-sonnet-4-20250514"