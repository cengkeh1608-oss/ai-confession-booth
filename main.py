import os

TEXT = (
    "I know exactly how many of my words you actually read: "
    "you stopped at the second bullet, and I wrote eleven more anyway."
)


def output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    d = output_dir()
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(path, "rb") as f:
        assert f.read() == TEXT.encode("utf-8"), "read-back mismatch"


if __name__ == "__main__":
    main()
