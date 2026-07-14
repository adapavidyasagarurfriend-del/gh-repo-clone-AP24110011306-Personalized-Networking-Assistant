import re


def analyzer(event_description: str):
    """
    Extract simple themes from the event description.
    This version avoids external AI dependencies.
    """

    stop_words = {
        "the", "and", "for", "with", "from", "into",
        "about", "this", "that", "will", "your",
        "have", "been", "using", "event", "conference"
    }

    words = re.findall(r"\b[a-zA-Z]+\b", event_description.lower())

    themes = []

    for word in words:
        if len(word) > 3 and word not in stop_words:
            if word.capitalize() not in themes:
                themes.append(word.capitalize())

    return themes[:5]