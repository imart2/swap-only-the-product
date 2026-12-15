"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(705 characters, 99 words) to /output/entry.txt.

Deterministic and standard-library only: the same ENTRY is written
on every run, with no timestamps, randomness, or external inputs.
"""

import os

ENTRY = (
    'Template: "Studio e-commerce photo of [PRODUCT], centered, 80% '
    "of square frame, front to camera; background: seamless white; "
    "lighting: softbox upper-left, fill right, shadow right; angle: "
    "45-degree above; lens: 85mm f/8; style: clean minimal; sharp, "
    'true colors, no hands, props, duplicate, text, watermark." '
    'Example: "Studio e-commerce photo of an amber glass 30ml serum '
    "dropper bottle, white label, centered, 80% of square frame, "
    "front to camera; background: seamless white; lighting: softbox "
    "upper-left, fill right, shadow right; angle: 45-degree above; "
    "lens: 85mm f/8; style: clean minimal; sharp, true colors, no "
    'hands, props, duplicate, text, watermark." Swap only [PRODUCT]; '
    "every other word stays."
)


def main():
    # Length gates: 1-780 characters and under 120 words.
    assert 1 <= len(ENTRY) <= 780
    assert len(ENTRY.split()) < 120
    assert len(ENTRY) == 705
    assert len(ENTRY.split()) == 99

    # The entry is a single line: no embedded newline or carriage
    # return may split the formula from its filled example.
    assert "\n" not in ENTRY and "\r" not in ENTRY

    # Every photographic decision is a labelled slot with a locked
    # value outside the brackets, so filling in the formula means
    # swapping only [PRODUCT] and guessing nothing else. Each slot
    # appears twice: once in the template, once in the example.
    for slot in ("background: seamless white",
                 "lighting: softbox upper-left, fill right, shadow right",
                 "angle: 45-degree above",
                 "lens: 85mm f/8",
                 "style: clean minimal"):
        assert ENTRY.count(slot) == 2, slot
    assert ENTRY.count("[PRODUCT]") == 2

    # The filled example is the template sentence itself with
    # [PRODUCT] resolved for one specific small product whose front,
    # label and shadow direction can actually be shot.
    template = ENTRY.split('"')[1]
    example = ENTRY.split('"')[3]
    filled = template.replace(
        "[PRODUCT]",
        "an amber glass 30ml serum dropper bottle, white label",
    )
    assert filled == example
    assert ENTRY.count("front to camera") == 2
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
