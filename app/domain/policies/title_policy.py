def normalize_title(value: str) -> str:
    title = " ".join(value.strip().split())
    if not title:
        raise ValueError("title is required")
    if len(title) > 120:
        raise ValueError("title must have at most 120 characters")
    return title
