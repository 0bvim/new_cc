def ft_count_harvest_recursive() -> None:
    days_until_harvest: int = int(input("Days until harvest: "))

    def recursive_count(current_day: int, target_day: int):
        if current_day >= target_day:
            return print("Harvest time!")
        
        print(f"Day {current_day + 1}")
        recursive_count(current_day + 1, target_day)

    recursive_count(0, days_until_harvest)
