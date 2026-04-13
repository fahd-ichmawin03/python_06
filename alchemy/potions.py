import elements as root_elements
from . import elements as local_elements


def healing_potion() -> str:
    earth = local_elements.create_earth()
    air = local_elements.create_air()
    return f"Healing potion brewed with '{earth}' and '{air}'"


def strength_potion() -> str:
    fire = root_elements.create_fire()
    water = root_elements.create_water()
    return f"Strength potion brewed with '{fire}' and '{water}'"
