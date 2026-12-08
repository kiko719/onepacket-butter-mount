"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

Angle: monter au beurre -- reduce the broth, then mount it with cold
butter off the heat, so the sauce turns glossy and lacquers every
strand. A restaurant technique, a fridge staple, no egg, no cheese,
no chili oil.
"""

import os

MAX_CHARS = 180

LINE = (
    "Reduce the broth by half, then whisk in a knob of cold butter "
    "off the heat until the sauce turns glossy and lacquers every "
    "strand like silk."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
