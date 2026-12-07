from typing import Literal, TypeAlias

Ingredient: TypeAlias = Literal["earth", "air", "fire", "water"]


def light_spell_allowed_ingredients() -> list[Ingredient]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    # ruff: ignore[import-outside-top-level]
    from alchemy.grimoire.light_validator import validate_ingredients

    result = validate_ingredients(ingredients)
    match result:
        case ["VALID", _]:
            decision = "recorded"
        case ["INVALID", _]:
            decision = "rejected"
    return f"{spell_name} {decision}"
