import wikipedia


def fact_check(topic: str):
    """
    Get a short factual summary from Wikipedia.
    """

    try:
        summary = wikipedia.summary(topic, sentences=3)

        page = wikipedia.page(topic)

        return {
            "topic": topic,
            "summary": summary,
            "source": page.url,
            "success": True
        }

    except wikipedia.exceptions.DisambiguationError as e:
        return {
            "topic": topic,
            "summary": f"Multiple topics found. Try one of these: {', '.join(e.options[:5])}",
            "source": "",
            "success": False
        }

    except wikipedia.exceptions.PageError:
        return {
            "topic": topic,
            "summary": "No information found.",
            "source": "",
            "success": False
        }

    except Exception as e:
        return {
            "topic": topic,
            "summary": str(e),
            "source": "",
            "success": False
        }