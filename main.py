"""Save the Oversalted Soup: write the rescue plan to /output/entry.txt."""

import os

ENTRY = """Skip the potato trick: it cannot pull dissolved salt out.
1. For a 3-litre pot, ladle 1.5 litres into a jar; refrigerate it as tomorrow's salty stock, nothing wasted.
2. Add 1.2 litres hot water, 150g red lentils and 300g diced potato and carrot; simmer 12 minutes, stirring twice, until lentils collapse.
3. Taste at minute 15. Still sharp? Swap 500ml soup into the jar for 500ml hot water; simmer 2 minutes.
4. Off heat, stir in 1 tablespoon lemon juice, 1 teaspoon sugar and 1 tablespoon olive oil; rest 1 minute, serve.
Why it works: halving the salty broth halves the salt; the saved jar seasons another pot, and acid and fat rebalance flavour.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"[{len(ENTRY)} chars, {len(ENTRY.split())} words -> /output/entry.txt]")


if __name__ == "__main__":
    main()
