def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    print(f"{str.capitalize(seed_type)} seeds: {quantity} {get_unit(unit)}")

def get_unit(unit: str) -> str:
    match unit:
        case "area":
            return "square meters"
        case "grams":
            return "total"
        case "packets":
            return "available"
        
    return "Unknown unit type"

