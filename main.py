"""One-line excuse entry: a developer blames a missing config file that only ever existed on their own laptop.

The joke lands because the config was supposedly committed and backed up, yet somehow only lives on one machine.
"""

EXCUSE_LINE = "The README says 'works on my machine' because the config file it needs lives in a folder I swore I committed, on a laptop I swore I backed up."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE_LINE + "\n")


if __name__ == "__main__":
    main()
