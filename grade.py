PARTS = {
    "Final exam": 50,
    "Mid exam": 25,
    "Homework 1": 5,
    "Homework 2": 5,
    "Tutorials": 10,
    "Attendance": 5,
}

# Minimum total for each letter, highest first. Below 60 is F.
SCALE = [(95, "A+"), (90, "A"), (85, "B+"), (80, "B"),
         (75, "C+"), (70, "C"), (65, "D+"), (60, "D")]


def letter(total):
    return next((g for minimum, g in SCALE if total >= minimum), "F")


def ask(name, maximum):
    while True:
        try:
            mark = float(input(f"{name} (out of {maximum}): "))
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= mark <= maximum:
            return mark
        print(f"  Mark must be between 0 and {maximum}.")


assert [letter(t) for t in (100, 95, 94.5, 90, 85, 80, 75, 70, 65, 60, 59.9, 0)] == \
       ["A+", "A+", "A", "A", "B+", "B", "C+", "C", "D+", "D", "F", "F"]

if __name__ == "__main__":
    total = sum(ask(name, maximum) for name, maximum in PARTS.items())
    print(f"\nTotal: {total:g} / 100")
    print(f"Grade: {letter(total)}")
