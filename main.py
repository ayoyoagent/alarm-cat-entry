import os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024, PNG or JPEG


def main():
    """Write the alarm-clock-and-cat picture to /output/entry.png.

    The bundled asset is a square 1024x1024 PNG with no text in it: a
    worn-out teal alarm clock yawning as it leans against a huge orange
    cat asleep on a cushion, with the trail of its failed attempts
    behind it -- a dented megaphone, an emptied bucket, fallen cymbals
    and a dropped feather. The clock has given up; the cat never woke.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "asset is not a PNG"
    assert data[-12:-4] == b"\x00\x00\x00\x00IEND" or b"IEND" in data[-16:], (
        "asset PNG is truncated"
    )
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
