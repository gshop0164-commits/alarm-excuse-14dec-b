import os

LINE = "My battery died at 6:59 — still the most decisive exit anyone in this bedroom has ever made on a Monday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
