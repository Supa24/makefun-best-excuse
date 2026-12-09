"""make.fun entry: Best Excuse Wins — writes one excuse sentence to entry.txt."""

import os

ENTRY = "The deadline slipped because our deploy worked perfectly — in the demo, for the CEO, on a laptop we can no longer find."

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
