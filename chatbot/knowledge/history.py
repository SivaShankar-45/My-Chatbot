history_notes = {
    "world war 1": "World War I (1914–1918) was a global conflict centered in Europe, involving many of the world's great powers after the assassination of Archduke Franz Ferdinand.",
    "world war i": "World War I (1914–1918) was a global conflict centered in Europe, involving many of the world's great powers after the assassination of Archduke Franz Ferdinand.",
    "world war 2": "World War II (1939–1945) was a global war that involved most of the world’s nations, starting with Germany’s invasion of Poland.",
    "world war ii": "World War II (1939–1945) was a global war that involved most of the world’s nations, starting with Germany’s invasion of Poland.",
    "industrial revolution": "The Industrial Revolution was a period from the late 1700s to the 1800s when new machines, factories, and technologies transformed how goods were produced.",
    "french revolution": "The French Revolution (1789–1799) was a major period of social and political change in France that ended the monarchy and inspired democratic ideas.",
    "indian independence": "India gained independence from British rule on 15 August 1947, led by movements involving leaders like Mahatma Gandhi and Jawaharlal Nehru.",
}


def get_history_note(topic: str) -> str | None:
    """
    Return a short history note for a known topic.
    Accepts phrases like 'tell me about world war 2' or 'what is the industrial revolution'.
    """
    t = topic.lower().strip()

    # Remove some common question words/phrases
    prefixes = [
        "tell me about ",
        "what is ",
        "what was ",
        "explain ",
        "describe ",
    ]
    for prefix in prefixes:
        if t.startswith(prefix):
            t = t[len(prefix) :].strip()

    if t in history_notes:
        return history_notes[t]

    # Fuzzy contains match
    for key, value in history_notes.items():
        if key in t:
            return value

    return None



