import os

ENTRY = (
    "Coat-Check Day: hand your coat to nobody, keep ticket No. 7, "
    "and claim it at 9:47 like a total stranger."
)


def main():
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
