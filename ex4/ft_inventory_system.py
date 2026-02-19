import sys


def parse_inventory(args):
    """Parse command line arguments into inventory dictionary"""
    inventory = dict()
    for arg in args:
        if ':' in arg:
            parts = arg.split(':')
            item_name = parts[0]
            quantity = int(parts[1])
            inventory[item_name] = quantity
    return inventory


def get_total_items(inventory):
    """Calculate total number of items in inventory"""
    total = 0
    for quantity in inventory.values():
        total += quantity
    return total


def get_sorted_inventory(inventory):
    """Sort inventory by quantity (descending), then by name"""
    # Convert to list of tuples (item, quantity)
    items_list = list(inventory.items())
    # Sort by quantity descending, then by name ascending
    sorted_items = sorted(items_list, key=lambda x: (-x[1], x[0]))
    return sorted_items


def get_most_abundant(inventory):
    """Find the item with highest quantity"""
    max_item = None
    max_quantity = 0
    for item, quantity in inventory.items():
        if quantity > max_quantity:
            max_quantity = quantity
            max_item = item
    return max_item, max_quantity


def get_least_abundant(inventory):
    """Find the item with lowest quantity"""
    min_item = None
    min_quantity = float('inf')
    for item, quantity in inventory.items():
        if quantity < min_quantity:
            min_quantity = quantity
            min_item = item
    return min_item, min_quantity


def categorize_items(inventory):
    """Categorize items by abundance"""
    moderate = dict()
    scarce = dict()

    for item, quantity in inventory.items():
        if quantity > 3:
            moderate[item] = quantity
        else:
            scarce[item] = quantity

    return moderate, scarce


def get_restock_needed(inventory):
    """Get items that need restocking (quantity == 1)"""
    restock = []
    sorted_items = get_sorted_inventory(inventory)
    for item, quantity in sorted_items:
        if quantity == 1:
            restock.append(item)
    return restock


def ft_inventory_system():
    """Main inventory system function"""
    # Parse command line arguments
    if len(sys.argv) < 2:
        print("Usage: python3 ft_inventory_system.py item:quantity ...")
        return

    inventory = parse_inventory(sys.argv[1:])

    if len(inventory) == 0:
        print("No valid items provided")
        return

    # Calculate statistics
    total_items = get_total_items(inventory)
    unique_types = len(inventory)
    sorted_inventory = get_sorted_inventory(inventory)
    most_item, most_qty = get_most_abundant(inventory)
    least_item, least_qty = get_least_abundant(inventory)
    moderate, scarce = categorize_items(inventory)
    restock = get_restock_needed(inventory)

    # Display results
    print("=== Inventory System Analysis ===")
    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {unique_types}")

    print("\n=== Current Inventory ===")
    for item, quantity in sorted_inventory:
        percentage = (quantity / total_items) * 100
        unit_word = "unit" if quantity == 1 else "units"
        print(f"{item}: {quantity} {unit_word} ({percentage:.1f}%)")

    print("\n=== Inventory Statistics ===")
    most_unit = "unit" if most_qty == 1 else "units"
    least_unit = "unit" if least_qty == 1 else "units"
    print(f"Most abundant: {most_item} ({most_qty} {most_unit})")
    print(f"Least abundant: {least_item} ({least_qty} {least_unit})")

    print("\n=== Item Categories ===")
    if len(moderate) > 0:
        print(f"Moderate: {moderate}")
    if len(scarce) > 0:
        print(f"Scarce: {scarce}")

    print("\n=== Management Suggestions ===")
    print(f"Restock needed: {restock}")

    print("\n=== Dictionary Properties Demo ===")
    keys_str = ", ".join(inventory.keys())
    print(f"Dictionary keys: {keys_str}")
    values_str = ", ".join(str(v) for v in inventory.values())
    print(f"Dictionary values: {values_str}")
    sample_item = list(inventory.keys())[0]
    is_in_inventory = sample_item in inventory
    print(f"Sample lookup - '{sample_item}' in inventory: {is_in_inventory}")


if __name__ == "__main__":
    ft_inventory_system()
