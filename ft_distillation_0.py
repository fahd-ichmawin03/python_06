from alchemy.potions import healing_potion, strength_potion


def main() -> None:
    h = healing_potion()
    s = strength_potion()
    print("=== Distillation 0 ===")
    print("Direct access to alchemy/potions.py")
    print("Testing strength_potion:", s)
    print("Testing healing_potion:", h)
    print()


if __name__ == "__main__":
    main()
