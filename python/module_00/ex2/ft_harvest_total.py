def ft_harvest_total() -> None:
    total: int = 0
    # note: I know, it should be done in another way xD
    for day in range(3):
        total += int(input(f"Day {day + 1} harvest: "))

    print(f"Total harvest: {total}")
