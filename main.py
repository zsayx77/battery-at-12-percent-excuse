"""Battery at 12 Percent: the funniest one-line excuse."""
import os

LINE = "You had 88% to find a charger. I only needed 12% to find an exit."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
