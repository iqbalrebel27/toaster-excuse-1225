"""Hostage in the Crumb Tray — one-line toaster excuse entry.

The setup quietly plants a wedding, the back half pays it off with the
missing ring hiding in the neglected crumb tray, and the toaster ends
the line still holding that ring hostage — leverage, not just smoke.
"""

import os

TEXT = (
    "I burned it black because you haven't emptied my crumb tray since "
    "your wedding — your missing wedding ring is in there, and I'm keeping it."
)


def main() -> None:
    assert "\n" not in TEXT, "entry must be exactly one line"
    assert len(TEXT) <= 160, f"entry is {len(TEXT)} chars, limit is 160"
    assert not (TEXT.startswith('"') and TEXT.endswith('"')), (
        "entry must not be wrapped in quotation marks"
    )
    assert TEXT.startswith("I "), "entry is voiced by the toaster itself"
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
