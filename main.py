import os

ENTRY = (
    "At 3%, I am still your boarding pass, "
    "bank login and front-door key; "
    "the charger is the only thing you packed light."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
