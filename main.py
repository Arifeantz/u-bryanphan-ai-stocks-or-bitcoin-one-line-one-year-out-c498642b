import os

LINE = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "billions of prompts pay daily rent to chips, while Bitcoin "
    "sits in a vault hoping the next tenant arrives."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
