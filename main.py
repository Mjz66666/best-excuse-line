"""Write the fixed entry for the make.fun Best Excuse Wins bounty."""

import os

SENTENCE = "My report was ready at 4:59, but my laptop chose that exact minute to install updates and held it hostage until Monday."


def validate(sentence):
    if not 1 <= len(sentence) <= 140:
        raise ValueError(f"Entry must contain 1–140 characters, got {len(sentence)}")


def write_entry(sentence):
    validate(sentence)
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(sentence + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    write_entry(SENTENCE)
