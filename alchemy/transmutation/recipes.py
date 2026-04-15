from ..elements import create_air  # relative import
from alchemy.potions import strength_potion  # absolute import
from elements import create_fire  # root module import


def lead_to_gold() -> str:
    return (
        "Recipe transmuting Lead to Gold: brew "
        f"'{create_air()}' and '{strength_potion()}' mixed with '{create_fire()}'"
    )
