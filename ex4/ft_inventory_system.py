#!/usr/bin/env python3

import sys


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    i: int = 0
    inventory: dict[str, int] = {}
    for arg in sys.argv:
        if i > 0:
            parts: list[str] = arg.split(":")
            if len(parts) != 2 or not parts[0].strip():
                print(f"Error - invalid parameter '{arg}'")
            else:
                item: str = parts[0].strip()
                try:
                    quantity: int = int(parts[1])
                    if quantity <= 0:
                        print(f"Quantity error for '{item}': "
                              "quantity must be greater than 0")
                    elif item in inventory:
                        print(f"Redundant item '{item}' - discarding")
                    else:
                        inventory[item] = quantity
                except ValueError as error:
                    print(f"Quantity error for '{item}': {error}")
        i += 1
    print(f"Got inventory: {inventory}")

    list_keys: list[str] = list(inventory.keys())
    print(f"Item list: {list_keys}")

    total_values: int = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_values}")

    for item in inventory:
        percentage: float = round(inventory[item] / total_values * 100, 1)
        print(f"Item {item} represents {percentage}%")

    most_item: str = ""
    most_quantity: int = 0
    least_item: str = ""
    least_quantity: int = 0
    first: bool = True
    for item in inventory:
        if first:
            most_item = item
            most_quantity = inventory[item]
            least_item = item
            least_quantity = inventory[item]
            first = False
        else:
            if inventory[item] > most_quantity:
                most_item = item
                most_quantity = inventory[item]

            if inventory[item] < least_quantity:
                least_item = item
                least_quantity = inventory[item]
    if inventory:
        print(f"Item most abundant: {most_item} with quantity {most_quantity}")
        print(f"Item least abundant: {least_item} "
              f"with quantity {least_quantity}")
    else:
        print("Inventory is empty.")

    new_item: str = "magic_item"
    i = 1
    while new_item in inventory:
        new_item = f"magic_item_{i}"
        i += 1
    inventory.update({new_item: 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    inventory_system()
