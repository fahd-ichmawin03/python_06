import elements


def main() -> None:
    print("=== Alembic 0 ===")
    print("Using: import... structure to access elements.py")

    resultat = elements.create_fire()
    print(f"Testing create_fire: {resultat}")


if __name__ == "__main__":
    main()
