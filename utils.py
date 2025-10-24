import base64
from PIL import Image
import io

def allowed_file(filename: str, allowed_extensions: set):
    parts = filename.rsplit(".", 1)
    if len(parts) != 2:
        return False
    return parts[1].lower() in {e.lower() for e in allowed_extensions}

def image_to_base64_bytes(filepath: str, format: str = "JPEG", resize_max: int = None) -> str:
    with Image.open(filepath) as img:
        if resize_max is not None:
            img.thumbnail((resize_max, resize_max))
        buffer = io.BytesIO()
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        img.save(buffer, format=format, quality=90)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")
