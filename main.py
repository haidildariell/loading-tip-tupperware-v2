"""Funniest Loading Screen Tip for Real Life Wins entry."""

LINE = "Tip: label your Tupperware lids, or the drawer will fill with orphaned plastic and you'll spend Sunday night holding one lid over an empty container like a man proposing to a bowl."


def write_entry(path):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


def main():
    write_entry("/output/entry.txt")
    write_entry("./entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
