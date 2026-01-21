import httpx
from langchain_openai import ChatOpenAI
from settings import LLMGW_CONFIG, LLM_MODEL

def _get_custom_http_client():
    """
    Get the custom HTTP client configured for LLMGW.
    Args:
        None
    Returns:
        An instance of httpx.Client configured with LLMGW headers.
    """
    return httpx.Client(
        headers={
            "api-key": LLMGW_CONFIG["API_KEY"],
            "workspacename": LLMGW_CONFIG["WORKSPACE"],
        }
    )

def init_openai_model():
    """
    Initialize the OpenAI chat model with custom HTTP client.
    To have more control over the model configuration, initialize it
    will be directly using the provider (OpenAI) package
    Args:
        None
    Returns:
        An instance of ChatOpenAI configured with LLMGW settings.
    """
    http_client = _get_custom_http_client()
    openai_model = ChatOpenAI(
        api_key=LLMGW_CONFIG["API_KEY"],
        base_url=LLMGW_CONFIG["API_BASE"],
        http_client=http_client,
        model=LLM_MODEL,
    )
    return openai_model

