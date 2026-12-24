def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == 'packets'):
        print(seed_type.capitalize(), "seeds: ", end='')
        print(f"{quantity} {unit}", end='')
        print(" available")
    elif (unit == "grams"):
        print(seed_type.capitalize(), "seeds: ", end='')
        print(f"{quantity} {unit}", end='')
        print(" total")
    elif unit == "area":
        print(seed_type.capitalize(), "seeds: ", end='')
        print(f"cover {quantity} ", end='')
        print(" square meters")
    else:
        print("Unknown unit type")
