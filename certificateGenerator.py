import os
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont

TEMPLATES = {
    3: "certTemplates/<EVENT>_Exceptional.jpg",
}
DEFAULT_TEMPLATE = "certTemplates/<EVENT>_Participation.jpg"

FONT_PATH = os.getenv("CERT_FONT_PATH", "fonts/<YOUR_FONT>.ttf")
FONT_SIZE = 100
TEXT_COLOR = "#524386"
TEXT_Y_POSITION = 1012


def generate_certificate(name: str, certificate_type: int) -> BytesIO:
    template = TEMPLATES.get(certificate_type, DEFAULT_TEMPLATE)

    with Image.open(template) as img:
        img = img.convert("RGB")
        draw = ImageDraw.Draw(img)
        font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

        left, _, right, _ = draw.textbbox((0, 0), name, font=font)
        x = (img.width - (right - left)) / 2
        draw.text((x, TEXT_Y_POSITION), name, fill=TEXT_COLOR, font=font)

        img_io = BytesIO()
        img.save(img_io, "JPEG", quality=95)

    img_io.seek(0)
    return img_io
