"""The Pillow's Alibi: one funny line, spoken by the pillow."""

import os

# Final (candidate #1, 29/30): confession + pillow grudge (nine years of
# drool) + three accomplices in escalating roles, guard twist last.
# Beats runner-up #2: no payment/auction plot, stronger pillow voice.
ENTRY = (
    "I held him till 7:53 on purpose: nine years of drool earns one "
    "morning, his wife brought popcorn, kid filmed it, and the dog "
    "stood guard."
)


def validate(entry: str) -> None:
    # Kit gate: UTF-8 text, 1-160 characters, not only white space.
    assert 1 <= len(entry) <= 160, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Judge order: pillow defending itself, specific numbers, twist last.
    assert entry.startswith("I held him till 7:53")
    assert "nine years of drool" in entry
    assert entry.endswith("the dog stood guard.")


def main() -> None:
    validate(ENTRY)
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
