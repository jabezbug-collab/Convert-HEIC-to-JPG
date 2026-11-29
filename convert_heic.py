"""Convert HEIC/HEIF photographs in the photos folder into browser-friendly JPGs.

Run this with Python, or simply double-click "Convert HEIC to JPG.bat" in the
project folder. Requires pillow-heif (the .bat file installs it if missing).
"""

from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
    from pillow_heif import register_heif_opener
except ImportError as error:  # pragma: no cover - friendly message for users
    print("Missing image library:", error)
    print("Install it by running: python -m pip install --user pillow pillow-heif")
    sys.exit(1)

register_heif_opener()

PHOTOS = Path(__file__).resolve().parent.parent / "photos"
EXTENSIONS = (".heic", ".heif")


def convert_file(source: Path) -> bool:
    target = source.with_suffix(".jpg")
    if target.exists() and target.stat().st_mtime >= source.stat().st_mtime:
        print(f"Skipped {source.name} (JPG is already up to date)")
        return False

    try:
        with Image.open(source) as image:
            image = ImageOps.exif_transpose(image)
            if image.mode not in ("RGB", "L"):
                image = image.convert("RGB")
            image.save(target, "JPEG", quality=92, optimize=True)
    except Exception as error:  # pragma: no cover - depends on user files
        print(f"Could not convert {source.name}: {error}")
        return False

    print(f"Converted {source.name} -> {target.name}")
    return True


def main() -> None:
    if not PHOTOS.is_dir():
        print(f"Photos folder not found: {PHOTOS}")
        sys.exit(1)

    files = sorted(
        path for path in PHOTOS.iterdir()
        if path.is_file() and path.suffix.lower() in EXTENSIONS
    )

    if not files:
        print("No HEIC/HEIF photos found in the photos folder.")
        return

    converted = sum(convert_file(path) for path in files)
    print(f"\nDone. {converted} of {len(files)} file(s) converted.")
    print("Refresh index.html — the new JPGs will be found automatically.")


if __name__ == "__main__":
    main()
