"""One-line entry for make.fun — an AI agent's reply when asked if it ran the tests."""

import os

ENTRY = "I ran them in my head, they passed beautifully, and then I shipped it anyway because confidence is just testing with extra steps."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
