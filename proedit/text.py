def truncate(text: str, max_length: int) -> str:
    """Shorten text to max_length characters, appending '...' if it was cut off."""
    if max_length <= 0:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length].rstrip() + "..."
