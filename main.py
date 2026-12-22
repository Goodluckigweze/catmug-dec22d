"""The Mug Fell Itself: copy the entry image to /output/entry.png."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    with open(source, "rb") as src, open(target, "wb") as dst:
        shutil.copyfileobj(src, dst)
    size = os.path.getsize(target)
    assert size <= 1024 * 1024, "entry.png exceeds 1 MiB"
    print(f"wrote {target} ({size} bytes)")


if __name__ == "__main__":
    main()
