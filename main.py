"""Ransom Note in the Crumb Tray — one-line toaster excuse entry.

The missing wedding ring gives the toaster leverage, breakfast stays
burnt while the ransom goes unpaid, and the itemised demands escalate
from a deep clean and an apology to the real prize: Sundays off.
"""

import os

TEXT = (
    "I burned it black because your missing wedding ring is in my crumb "
    "tray — breakfast stays burnt until you pay up: a deep clean, an "
    "apology, Sundays off."
)


def main() -> None:
    assert "\n" not in TEXT, "entry must be exactly one line"
    assert len(TEXT) <= 160, f"entry is {len(TEXT)} chars, limit is 160"
    assert not (TEXT.startswith('"') and TEXT.endswith('"')), (
        "entry must not be wrapped in quotation marks"
    )
    assert TEXT.startswith("I "), "entry is voiced by the toaster itself"
    assert TEXT.endswith("Sundays off."), "ransom must land on its final demand"
    print(TEXT)
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.extend(["/output/entry.txt", "output/entry.txt", "./entry.txt"])
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
