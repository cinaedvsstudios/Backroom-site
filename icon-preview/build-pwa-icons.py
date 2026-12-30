"""Build the Backroom PWA icons from the unmodified transparent square logo."""
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
with Image.open(root / "backdoorlogo.png") as original:
    source = original.convert("RGBA")
    if source.width != source.height:
        raise ValueError("Expected a square source; refuse to stretch the logo")
    for size in (192, 512, 180):
        icon = source.resize((size, size), Image.Resampling.LANCZOS)
        assert icon.getextrema()[3][0] == 0
        icon.save(root / f"backroom-pwa-{size}.png", optimize=True)
        print(f"backroom-pwa-{size}.png: {size}x{size}, transparent")
