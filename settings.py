import os
from dotenv import load_dotenv

load_dotenv()

LLMGW_API_KEY = os.getenv("LLMGW_API_KEY")
LLMGW_WORKSPACE = os.getenv("LLMGW_WORKSPACE")
LLMGW_API_BASE = os.getenv("LLMGW_API_BASE")

LLMGW_CONFIG = {
    "API_KEY": LLMGW_API_KEY,
    "WORKSPACE": LLMGW_WORKSPACE,
    "API_BASE": LLMGW_API_BASE,
}

LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o")