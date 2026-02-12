from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
import datetime

# Tool implementation
def get_current_time(city: str) -> dict:
    """Get the current time for a given city."""
    return {
        "status": "success",
        "city": city,
        "time": "10:30 AM"
    }

def get_restaurant_reviews(restaurant_name: str, city: str) -> dict:
    """Fetch restaurant reviews for a given restaurant and city."""
    # Mock data for demonstration
    reviews = [
        {"user": "John", "rating": 4.5, "comment": "Great food and service!"},
        {"user": "Jane", "rating": 3.0, "comment": "Average experience."},
        {"user": "Bob", "rating": 5.0, "comment": "Excellent ambiance and taste."}
    ]
    return {
        "restaurant": restaurant_name,
        "city": city,
        "reviews": reviews,
        "average_rating": sum(r["rating"] for r in reviews) / len(reviews)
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
    instruction="You are a helpful assistant for restaurant information and reviews.",
    tools=[get_current_time, get_restaurant_reviews],
)