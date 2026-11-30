"""Entry for make.fun: writes the approved text to entry.txt (stdlib only)."""
import os

MAX_CHARS = 120


def get_text():
    return 'Sorry I am late - my toddler hid my car keys inside the dog, and the vet does not open until nine.'

def main():
    text = get_text()
    if not text or len(text) > MAX_CHARS:
        raise ValueError("entry text must be non-empty and within the char cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
