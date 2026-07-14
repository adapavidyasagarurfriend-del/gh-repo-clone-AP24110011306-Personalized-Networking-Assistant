def generate_starters(event_description: str, interests: list, themes: list):
    """
    Generate conversation starters without using external AI.
    """

    starters = []

    interests_text = ", ".join(interests) if interests else "technology"

    if themes:
        starters.append(
            f"I noticed this event focuses on {themes[0]}. What's your experience with it?"
        )

    starters.append(
        f"I'm interested in {interests_text}. What brings you to this event?"
    )

    starters.append(
        "What session or topic are you most excited about today?"
    )

    return starters