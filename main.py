"""Write the snooze excuse to /output/entry.txt (deterministic)."""

import os

LINE = (
    "Five more minutes, alarm — last night's me swore morning me would "
    "be a different person, and that liar still hasn't shown up."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
