def go_to_print(day: int, x: int = 1) -> None:
    if (x > day):
        print("Harvest time!")
        return
    print("Day ", x)
    go_to_print(day, x + 1)


def ft_count_harvest_recursive() -> None:
    day = int(input("Days until harvest: "))
    go_to_print(day)
