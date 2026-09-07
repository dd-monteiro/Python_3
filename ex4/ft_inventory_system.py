#!/usr/bin/env python3

import sys


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    i = 0
    inventory = {}
    for arg in sys.argv:
        if i > 0:
            parts = arg.split(":")
            if len(parts) != 2:
                print(f"Error - invalid parameter '{arg}'")
            else:
                item = parts[0]
                try:
                    quantity = int(parts[1])
                    if quantity <= 0:
                        print(f"Quantity error for '{item}':"
                              "quantity must be greater than 0")
                    elif item in inventory:
                        print(f"Redundant item '{item}' - discarding")
                    else:
                        inventory[item] = int(quantity)
                except ValueError as error:
                    print(f"Quantity error for {arg}: {error}")
        i += 1
    print(f"Got inventory: {inventory}")

    list_keys = list(inventory.keys())
    print(f"Item list: {list_keys}")

    total_values = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} itens: {total_values}")

    for item in inventory:
        percentage = round(inventory[item] / total_values * 100, 1)
        print(f"Item {item} represents {percentage}%")

    most_item = ""
    most_quantity = 0
    least_item = ""
    least_quantity = 0
    first = True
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
    print(f"Item most abundant: {most_item} with quantity {most_quantity}")
    print(f"Item least abundant: {least_item} with quantity {least_quantity}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    inventory_system()
