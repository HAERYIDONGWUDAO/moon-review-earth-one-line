from pathlib import Path
ENTRY = 'Four billion years of tides, and you finally looked up — then put a flag in me and left. 3 stars: beautiful lights, terrible tenant.'
LIMIT = 140
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
if __name__ == "__main__":
    assert "\n" not in ENTRY.strip() and len(ENTRY) <= 140
    assert "tides" in ENTRY
    main()
