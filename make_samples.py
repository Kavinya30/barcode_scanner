"""Create test images. Needs: pip install "qrcode[pil]" python-barcode"""
import qrcode, barcode
from barcode.writer import ImageWriter

qrcode.make("https://github.com").save("samples/qr_url.png")
qrcode.make("Hello from Barcode Scanner").save("samples/qr_text.png")
for kind, value, name in [("ean13", "590123412345", "ean13"), ("code128", "PORTFOLIO-2026", "code128")]:
    barcode.get(kind, value, writer=ImageWriter()).save(f"samples/{name}")
