"""Rock-Paper-Scissors game supporting custom circular options and rating persistence."""

import os
import random

DEFAULT_OPTIONS = ["rock", "paper", "scissors"]


def load_rating(name, filepath="rating.txt"):
    """Return stored integer rating for player name from filepath, or 0 if absent."""
    if not os.path.exists(filepath):
        return 0
    with open(filepath, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) >= 2 and parts[0] == name:
                try:
                    return int(parts[1])
                except ValueError:
                    return 0
    return 0


def parse_options(raw_line):
    """Parse comma-separated options or return DEFAULT_OPTIONS on empty input."""
    stripped = raw_line.strip()
    if not stripped:
        return list(DEFAULT_OPTIONS)
    return [opt.strip() for opt in stripped.split(",") if opt.strip()]


def beats_user_set(options, user_choice):
    """Return the set of options that defeat user_choice under the circular half-list rule."""
    idx = options.index(user_choice)
    rotated = options[idx + 1:] + options[:idx]
    return set(rotated[:len(rotated) // 2])


def main():
    """Run interactive Rock-Paper-Scissors session."""
    name = input("Enter your name: ").strip()
    print(f"Hello, {name}")

    rating = load_rating(name)
    options = parse_options(input())
    print("Okay, let's start")

    while True:
        choice = input().strip()
        if choice == "!exit":
            print("Bye!")
            break
        if choice == "!rating":
            print(f"Your rating: {rating}")
            continue
        if choice not in options:
            print("Invalid input")
            continue

        comp_choice = random.choice(options)
        if comp_choice == choice:
            print(f"There is a draw ({comp_choice})")
            rating += 50
        elif comp_choice in beats_user_set(options, choice):
            print(f"Sorry, but the computer chose {comp_choice}")
        else:
            print(f"Well done. The computer chose {comp_choice} and failed")
            rating += 100


if __name__ == "__main__":
    main()
