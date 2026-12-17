"""Interactive arithmetic test with two difficulty levels and optional file logging."""

import operator
import random

LEVEL_DESCRIPTIONS = {
    1: "simple operations with numbers 2-9",
    2: "integral squares of 11-29",
}

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
}


def ask_level():
    """Prompt until the user selects difficulty level 1 or 2."""
    prompt = (
        "Which level do you want? Enter a number:\n"
        f"1 - {LEVEL_DESCRIPTIONS[1]}\n"
        f"2 - {LEVEL_DESCRIPTIONS[2]}\n"
    )
    while True:
        choice = input(prompt).strip()
        if choice in ("1", "2"):
            return int(choice)
        print("Incorrect format.")


def generate_task(level):
    """Return (question_text, expected_answer) for the chosen level."""
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op_symbol = random.choice(tuple(OPERATIONS.keys()))
        return f"{a} {op_symbol} {b}", OPERATIONS[op_symbol](a, b)

    n = random.randint(11, 29)
    return str(n), n * n


def read_int_answer():
    """Keep reading input until the user enters a valid integer."""
    while True:
        raw = input().strip()
        try:
            return int(raw)
        except ValueError:
            print("Incorrect format.")


def main():
    """Run five arithmetic tasks, report the mark, and optionally save to results.txt."""
    level = ask_level()
    mark = 0
    total_tasks = 5

    for _ in range(total_tasks):
        question, expected = generate_task(level)
        print(question)
        if read_int_answer() == expected:
            print("Right!")
            mark += 1
        else:
            print("Wrong!")

    save_choice = input(
        f"Your mark is {mark}/{total_tasks}. Would you like to save the result? Enter yes or no.\n"
    ).strip()

    if save_choice.lower() in ("yes", "y"):
        name = input("What is your name?\n").strip()
        line = f"{name}: {mark}/{total_tasks} in level {level} ({LEVEL_DESCRIPTIONS[level]}).\n"
        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(line)
        print('The results are saved in "results.txt".')


if __name__ == "__main__":
    main()
