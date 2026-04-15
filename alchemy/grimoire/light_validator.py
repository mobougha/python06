def validate_ingredients(ingredients: str) -> str:
    # local import avoids circular dependency at import time
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    low = ingredients.lower()
    is_valid = any(item in low for item in allowed)
    status = "VALID" if is_valid else "INVALID"
    return f"{ingredients}- {status}"
