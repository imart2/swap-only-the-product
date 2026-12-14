"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(762 characters, 105 words) to /output/entry.txt.

Deterministic and standard-library only: the same ENTRY is written
on every run, with no timestamps, randomness, or external inputs.
"""

import os

ENTRY = (
    'Swap only [PRODUCT]; other slots locked. Template: "Studio e-commerce '
    "photo of a single [PRODUCT: color+material+object], centered, 80% of "
    "square frame, on [BACKGROUND: seamless white sweep], lit by [LIGHTING: "
    "softbox upper-left, fill card right], [ANGLE: 45-degree three-quarter "
    "above], [LENS: 85mm f/8], [STYLE: clean premium minimal], tack-sharp, "
    "true colors, soft contact shadow, no hands/props/watermark.\" Example: "
    '"Studio e-commerce photo of a single amber glass 30ml serum dropper '
    "bottle, centered, 80% of square frame, on a seamless white sweep, lit "
    "by a softbox upper-left with a fill card right, 45-degree three-quarter "
    "angle above, 85mm lens at f/8, clean premium minimal style, tack-sharp, "
    'true colors, soft contact shadow, no hands/props/watermark."'
)


def main():
    # Length gates: 1-780 characters and under 120 words.
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120

    # The entry is a single line: no embedded newline or carriage
    # return may split the formula from its filled example.
    assert "\n" not in ENTRY and "\r" not in ENTRY

    # The filled example must be fully resolved: after the
    # "Example:" marker no bracketed placeholder may remain, or a
    # reader copying it would ship an unfilled slot.
    example = ENTRY.split("Example:", 1)[1]
    assert "[" not in example and "]" not in example

    # Every photographic decision is a labelled slot with a locked
    # default, so filling in the formula means swapping only the
    # product and guessing nothing else.
    for slot in ("[PRODUCT:", "[BACKGROUND:", "[LIGHTING:", "[ANGLE:",
                 "[LENS:", "[STYLE:"):
        assert slot in ENTRY, slot
    assert ENTRY.startswith("Swap only [PRODUCT]; other slots locked.")

    # The filled example resolves every slot for one specific small
    # product, mirroring the template sentence so the one-swap reuse
    # is visible at a glance.
    assert "amber glass 30ml serum dropper bottle" in ENTRY
    assert "seamless white sweep" in ENTRY
    assert "85mm lens at f/8" in ENTRY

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
