from alchemy import create_air
from elements import create_fire

# ruff: ignore[relative-imports]
from ..potions import strength_potion


def lead_to_gold() -> str:
    air = create_air()
    fire = create_fire()
    parts = f"brew '{air}' and '{strength_potion()}' mixed with '{fire}'"
    return f"Recipe transmuting Lead to Gold: {parts}"
