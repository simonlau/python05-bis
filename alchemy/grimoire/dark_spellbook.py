from typing import Literal, TypeAlias

from alchemy.grimoire.dark_validator import validate_ingredients

Ingredient: TypeAlias = Literal["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_allowed_ingredients() -> list[Ingredient]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    status, validated_ingredients = validate_ingredients(ingredients)
    return f"{spell_name} ({validated_ingredients} - {status})"
