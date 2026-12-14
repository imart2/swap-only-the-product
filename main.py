"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(523 characters, 73 words) to /output/entry.txt.

Deterministic and standard-library only: the same ENTRY is written
on every run, with no timestamps, randomness, or external inputs.
"""

import os

ENTRY = (
    'Template: "Studio e-commerce photo of [PRODUCT], centered, filling '
    "80% of a square frame, front facing camera; background: seamless "
    "white sweep; lighting: softbox upper-left, fill card right, soft "
    "shadow falling right; angle: 45-degree three-quarter above; lens: "
    "85mm f/8; style: clean premium minimal; tack-sharp, true colors, "
    'accurate proportions, no hands, props, duplicate, text or '
    'watermark." Example: [PRODUCT] = "amber glass 30ml serum dropper '
    'bottle with a white label." Swap only [PRODUCT]; every other word '
    "stays."
)


def main():
    # Length gates: 1-780 characters and under 120 words.
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120

    # The entry is a single line: no embedded newline or carriage
    # return may split the formula from its filled example.
    assert "\n" not in ENTRY and "\r" not in ENTRY

    # Every photographic decision is a labelled slot with a locked
    # value outside the brackets, so filling in the formula means
    # swapping only [PRODUCT] and guessing nothing else.
    for slot in ("background: seamless white sweep",
                 "lighting: softbox upper-left, fill card right",
                 "angle: 45-degree three-quarter above",
                 "lens: 85mm f/8",
                 "style: clean premium minimal"):
        assert slot in ENTRY, slot
    assert ENTRY.count("[PRODUCT]") == 3

    # The filled example resolves [PRODUCT] for one specific small
    # product whose front, label and shadow direction can be shot.
    assert "amber glass 30ml serum dropper bottle with a white label" in ENTRY
    assert "front facing camera" in ENTRY
    assert "soft shadow falling right" in ENTRY
    assert ENTRY.endswith("Swap only [PRODUCT]; every other word stays.")

    # Write atomically, then read back and verify the exact text
    # landed, so a truncated or re-encoded entry cannot pass silently.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("entry.txt readback mismatch")


if __name__ == "__main__":
    main()
