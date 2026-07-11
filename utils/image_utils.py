from __future__ import annotations

from PIL import Image


def resize_image(image: Image.Image, size: int) -> Image.Image:
    """Resize an image to a square target size."""
    return image.resize((size, size))
