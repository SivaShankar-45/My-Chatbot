country_capitals = {
    "india": "New Delhi",
    "united states": "Washington, D.C.",
    "usa": "Washington, D.C.",
    "united kingdom": "London",
    "uk": "London",
    "france": "Paris",
    "germany": "Berlin",
    "japan": "Tokyo",
    "china": "Beijing",
    "australia": "Canberra",
    "canada": "Ottawa",
}


def get_country_info(topic: str) -> str | None:
    """
    Return a sentence about a country's capital, if known.
    Accepts inputs like 'india', 'capital of india', 'india capital'.
    """
    t = topic.lower()

    # Normalize patterns like "capital of india"
    if "capital of" in t:
        name = t.split("capital of", 1)[1].strip()
    elif "capital" in t:
        name = t.replace("capital", "").strip()
    else:
        name = t

    if not name:
        return None

    capital = country_capitals.get(name)
    if not capital:
        return None

    proper_name = name.title() if name != "usa" and name != "uk" else name.upper()
    return f"The capital of {proper_name} is {capital}."


