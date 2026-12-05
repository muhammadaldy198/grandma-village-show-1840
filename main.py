from pathlib import Path

TEXT = (
    "Grandma, it's a village talent show: your grandchild and their little "
    "robot helper build a singing teapot together, enter the contest, and "
    "the judges score every act out loud for all to see. The best act gets "
    "paid—hopefully enough for jam."
)


# One warm explanation, written exactly the same way every run.
def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
