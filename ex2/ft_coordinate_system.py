#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        position: str = input("Enter new "
                              "coordinates as floats in format 'x,y,z': ")

        try:
            input_x, input_y, input_z = position.split(",")
        except ValueError:
            print("Invalid syntax")
            continue

        try:
            x = float(input_x)
            if x - x != 0:
                raise ValueError("Coordinate must be finite")
        except ValueError as error:
            print(f"Error on parameter '{input_x}': {error}")
            continue

        try:
            y = float(input_y)
            if y - y != 0:
                raise ValueError("Coordinate must be finite")
        except ValueError as error:
            print(f"Error on parameter '{input_y}': {error}")
            continue

        try:
            z = float(input_z)
            if z - z != 0:
                raise ValueError("Coordinate must be finite")
        except ValueError as error:
            print(f"Error on parameter '{input_z}': {error}")
            continue

        return (x, y, z)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    position1: tuple = get_player_pos()
    print(f"Got a first tuple: {position1}")
    print(f"It includes: X={position1[0]}, Y={position1[1]}, Z={position1[2]}")

    center_distance: float = math.sqrt((position1[0] ** 2 +
                                        position1[1] ** 2 +
                                        position1[2] ** 2))

    print(f"Distance to center: {round(center_distance, 4)}")
    print()

    print("Get a second set of coordinates")
    position2: tuple = get_player_pos()

    distance_between = math.sqrt((position2[0] - position1[0]) ** 2 +
                                 (position2[1] - position1[1]) ** 2 +
                                 (position2[2] - position1[2]) ** 2)

    print(f"Distance between the 2 sets of "
          f"coordinates: {round(distance_between, 4)}")


if __name__ == "__main__":
    main()
