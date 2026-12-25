"""One Bowl, Five Minutes: best high-protein snack, plain text."""
import os

LINE = (
    "Whisk 3 eggs with cottage cheese, microwave 90 seconds, top with tuna, "
    "chili crisp and cucumber: 40g protein, one bowl, zero pans to wash."
)


assert 1 <= len(LINE) <= 180, len(LINE)


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
