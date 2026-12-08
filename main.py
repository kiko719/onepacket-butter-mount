"""One Packet, One Genius Upgrade -- butter mount / monter au beurre.

Writes a single vivid sentence to /output/entry.txt: the one genius
upgrade for a packet of instant noodles is to reduce the broth and
mount it with cold butter off the heat, so the sauce turns glossy
and lacquers every strand like silk. A restaurant technique using a
fridge staple -- no egg, no cheese, no chili oil.
"""

import os

MAX_CHARS = 180

SENTENCE = (
    "Reduce the broth by half, then whisk in a knob of cold butter "
    "off the heat until the sauce turns glossy and lacquers every "
    "strand like silk."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-%d chars, got %d" % (MAX_CHARS, len(text)))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
