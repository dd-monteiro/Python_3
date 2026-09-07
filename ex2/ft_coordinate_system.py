#!/usr/bin/env python3

import math


def get_player_pos() -> tuple:
    while True:
        position = input("Enter new coordinates as floats in format 'x,y,z': ")

        parameters = position.split(",")
        if len(parameters) != 3:
            print("Invalid syntax")
            continue

        try:
            x = float(parameters[0])
        except ValueError as error:
            print(f"Error on parameter '{parameters[0]}': {error}")
            continue

        try:
            y = float(parameters[1])
        except ValueError as error:
            print(f"Error on parameter '{parameters[1]}': {error}")
            continue

        try:
            z = float(parameters[2])
        except ValueError as error:
            print(f"Error on parameter '{parameters[2]}': {error}")
            continue

        return (x, y, z)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    position1 = get_player_pos()
    print(f"Got a first tuple: {position1}")
    print(f"In includes: X={position1[0]}, Y={position1[1]}, Z={position1[2]}")

    center_distance = math.sqrt((position1[0] ** 2 +
                                 position1[1] ** 2 +
                                 position1[2] ** 2))

    print(f"Distance to the center: {round(center_distance, 4)}")
    print()

    print("Get a second set of coordinates")
    position2 = get_player_pos()

    distance_between = math.sqrt((position2[0] - position1[0]) ** 2 +
                                 (position2[1] - position1[1]) ** 2 +
                                 (position2[2] - position1[2]) ** 2)

    print(f"Distance between the 2 sets of "
          f"coordinates: {round(distance_between, 4)}")


if __name__ == "__main__":
    main()
