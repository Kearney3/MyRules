"""Map display labels back to stable IDs for routing and icon assertions."""
from profiles import LABELS, profiles


def logical(text):
    for key, display in LABELS.items():
        text = text.replace(display, key)
    return text


def logical_profiles():
    return {name: logical(body) for name, body in profiles().items()}
