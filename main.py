import os


LINE = (
    "AI stocks will outrun Bitcoin over the next 12 months: "
    "their earnings collect rent every quarter, while Bitcoin earns "
    "nothing and waits for a richer believer."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
