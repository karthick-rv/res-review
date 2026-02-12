from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

# Tool implementation
def get_current_time(city: str) -> dict:
    """Get the current time for a given city."""
    return {
        "status": "success",
        "city": city,
        "time": "10:30 AM"
    }

root_agent = LlmAgent(
    name="root_agent",
    # Specify the provider prefix + HF repo owner so litellm can resolve the
    # Hugging Face model repository (owner/model).
    # Use Hugging Face router endpoint (router.huggingface.co) for inference.
    # Pass `base_url` so litellm uses the router endpoint rather than the
    # deprecated api-inference.huggingface.co URL.
    model=LiteLlm(
        model="huggingface/openai/gpt-oss-120b",
        base_url="https://router.huggingface.co",
    ),
    instruction="You are a helpful assistant.",
    tools=[get_current_time],
)