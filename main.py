"""Write the funniest text a dog would send its owner.

The program writes exactly one line (at most 160 characters) to
/output/entry.txt and also prints it, so a local run shows the entry.
"""

import os

ENTRY = (
    "emergency: grandma gave me roast chicken, a sweater, and a lawyer. "
    "she's filing for custody. bring treats if you want visitation rights."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, over the 160 cap"

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
