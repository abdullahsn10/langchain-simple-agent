import httpx
from langchain_openai import ChatOpenAI
from settings import LLMGW_CONFIG, LLM_MODEL

llm_http_client = httpx.Client(
    headers={
        "api-key": LLMGW_CONFIG["API_KEY"],
        "workspacename": LLMGW_CONFIG["WORKSPACE"],
    }
)

model  = ChatOpenAI(
    api_key=LLMGW_CONFIG["API_KEY"],
    base_url=LLMGW_CONFIG["API_BASE"],
    http_client=llm_http_client,
    model=LLM_MODEL,
)

with open("prompt.txt") as f:
    system_prompt = f.read()

