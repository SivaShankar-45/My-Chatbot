from .countries import get_country_info
from .facts import get_fact
from .history import get_history_note


def lookup_topic(raw_topic: str) -> str | None:
    """
    Try to answer a short topic question using the knowledge base.
    Returns a string answer or None if nothing matches.
    """
    topic = (raw_topic or "").strip().lower()
    if not topic:
        return None

    # Countries & capitals
    ans = get_country_info(topic)
    if ans:
        return ans

    # General facts (tech, science, etc.)
    ans = get_fact(topic)
    if ans:
        return ans

    # History notes
    ans = get_history_note(topic)
    if ans:
        return ans

    return None



