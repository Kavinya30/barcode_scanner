from pathlib import Path

import cv2

from scanner import scan


SAMPLES = Path(__name__).resolve().parent / "samples"


def test_all_bundled_samples_decode():
    expected = {
        "code128.png": ("CODE128", "PORTFOLIO-2026"),
        "ean13.png": ("EAN13", "5901234123457"),
        "qr_text.png": ("QRCODE", "Hello from Barcode Scanner"),
        "qr_url.png": ("QRCODE", "https://github.com"),
    }

    for filename, (code_type, data) in expected.items():
        image = cv2.imread(str(SAMPLES / filename))
        _, results = scan(image)
        assert any(item["type"] == code_type and item["data"] == data for item in results)


def test_blank_image_has_no_results():
    import numpy as np

    image = np.full((200, 200, 3), 255, np.uint8)
    _, results = scan(image)
    assert results == []
