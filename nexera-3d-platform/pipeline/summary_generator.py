import anthropic, os

def generate_summary(description: str) -> str:
    """Uses Claude to generate a short educational summary."""
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    message = client.messages.create(
        model="claude-opus-4-6",  # or claude-sonnet-4-6
        max_tokens=200,
        messages=[{
            "role": "user",
            "content": (
                f"Write a short 2-3 sentence educational summary about this object for "
                f"a workplace training module: '{description}'. "
                f"Include: what it is, its common use, and one safety or usage tip. "
                f"Keep it concise and professional."
            )
        }]
    )
    return message.content[0].text