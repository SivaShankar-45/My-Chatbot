fact_topics = {
    "python": "Python is a popular programming language known for its clear syntax and huge ecosystem of libraries.",
    "flask": "Flask is a lightweight web framework for Python that makes it easy to build web applications and APIs.",
    "ai": "AI (Artificial Intelligence) is about building systems that can learn, reason, and solve problems.",
    "machine learning": "Machine learning is a part of AI where models learn patterns from data instead of being explicitly programmed.",
    "internet": "The internet is a global network of computers that allows devices around the world to communicate and share information.",
}


def get_fact(topic: str) -> str | None:
    """
    Return a simple fact for topics like 'python', 'flask', 'ai', etc.
    Accepts inputs like 'python', 'about python', 'python language'.
    """
    t = topic.lower().strip()

    # Strip common prefixes
    for prefix in ["about ", "tell me about ", "what is ", "define "]:
        if t.startswith(prefix):
            t = t[len(prefix) :].strip()

    # Try exact match first
    if t in fact_topics:
        return fact_topics[t]

    # Try contains match
    for key, value in fact_topics.items():
        if key in t:
            return value

    return None



