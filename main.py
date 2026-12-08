import os
import tempfile
from pathlib import Path

ENTRY = "I backdate his condolences."


def validate(destination):
    content = (destination / "entry.txt").read_bytes()
    text = content.decode("utf-8")
    assert text.count("\n") == 0
    assert 1 <= len(text) <= 280
    assert not content.endswith(b"\n")
    assert b"\r" not in content
    assert text == ENTRY


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    except PermissionError:
        if "MAKEFUN_OUTPUT_DIR" in os.environ:
            raise
        destination = Path(__file__).resolve().parent / "out"
        try:
            destination.mkdir(parents=True, exist_ok=True)
            (destination / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
        except PermissionError:
            destination = Path(tempfile.mkdtemp(prefix="makefun-entry-", dir="/tmp"))
            destination.chmod(0o755)
            (destination / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
        print(f"Default output directory unavailable; fallback used: {destination / 'entry.txt'}")
    validate(destination)


if __name__ == "__main__":
    main()
