#!/usr/bin/env python3

import sys


def score_analytics() -> None:
    print("=== Player Score Analytics ===")
    if len(sys.argv) < 2:
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score 1> <score 2> ...")
        return
    scores = []
    i: int = 0
    for x in sys.argv:
        if i > 0:
            try:
                scores.append(int(x))
            except ValueError:
                print(f"Invalid parameter: {x}")
        i += 1

    if len(scores) == 0:
        print("No valid scores provided."
              "Usage: python3 ft_score_analytics.py <score 1> <score 2> ...")
        return

    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores) / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    score_analytics()
