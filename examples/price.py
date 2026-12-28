def discounted_cents(cents, percent):
    """Apply a whole percentage discount and round down to cents."""
    if cents < 0 or not 0 <= percent <= 100:
        raise ValueError("invalid price or discount")
    return cents * (100 - percent) // 100
