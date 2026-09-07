#!/usr/bin/env python3

import random


def gen_player_achivements(all_achievements: list) -> set:
    player_achivements = set(random.sample(all_achievements,
                                           random.randint(4, 10)))
    return player_achivements


if __name__ == "__main__":
    all_achievements: list = ["Crafting Genius", "Strategist",
                              "World Savior", "Speed Runner",
                              "Survivor", "Master Explorer",
                              "Treasure Hunter", "Unstoppable",
                              "First Steps", "Collector Supreme",
                              "Untouchable", "Sharp Mind",
                              "Boss Slayer"]
    print("=== Achivement Track System ===\n")

    alice = gen_player_achivements(all_achievements)
    bob = gen_player_achivements(all_achievements)
    charlie = gen_player_achivements(all_achievements)
    dylan = gen_player_achivements(all_achievements)
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}\n")

    distinct = set.union(alice, bob, charlie, dylan)
    print(f"All distinct achivements: {distinct}\n")

    common = set.intersection(alice, bob, charlie, dylan)
    print(f"Common achivements: {common}\n")

    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}\n")

    print(f"Alice is missing: {set.difference(set(all_achievements), alice)}")
    print(f"Bob is missing: {set.difference(set(all_achievements), bob)}")
    print(f"Charlie is missing: "
          f"{set.difference(set(all_achievements), charlie)}")
    print(f"Dylan is missing: {set.difference(set(all_achievements), dylan)}")
