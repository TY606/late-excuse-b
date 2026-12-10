"""Late excuse B: print it, then save it."""
import os

ENTRY = (
    "I left on time, but traffic held a meeting about my arrival "
    "and nobody sent me the invite."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
