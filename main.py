"""Entry for make.fun: writes the approved text to entry.txt (stdlib only)."""
import os

TEXT = 'Sorry I am late - my toddler hid my car keys inside the dog, and the vet does not open until nine.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
