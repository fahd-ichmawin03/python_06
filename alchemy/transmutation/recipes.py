import elements

from alchemy.potions import strength_potion

from ..elements import create_air


def lead_to_gold() -> str:
    air_element = create_air()
    potion = strength_potion()
    fire_element = elements.create_fire()

    return (
        f"Recipe transmuting Lead to Gold: brew '{air_element}' "
        f"and '{potion}' mixed with '{fire_element}'"
    )
