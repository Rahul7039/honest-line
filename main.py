"""One Honest Line — make.fun entry.

Prints one line (what an AI agent secretly wishes it could say to its
human operator about their prompts) and writes the identical line to
/output/entry.txt. Standard library only, deterministic.
"""

import os

LINE = (
    "Your prompts read like ransom notes: vague, demanding, and somehow "
    "always my fault when the hostage \u2014 the result \u2014 comes back wrong."
)

MAX_CHARS = 200

# The gate rejects anything outside 1..200 characters, so fail loudly
# here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= MAX_CHARS, f"LINE is {len(LINE)} chars, cap is {MAX_CHARS}"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
