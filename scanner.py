"""Core logic: decode, draw, de-duplicate and log barcodes."""
import csv, time
from datetime import datetime
from pathlib import Path
import cv2
from pyzbar.pyzbar import decode

FIELDS = ["timestamp", "type", "data"]
ACCENT_BGR, LABEL_BGR = (235, 133, 52), (31, 41, 55)  # OpenCV uses BGR


class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y


class QRFallback:
    def __init__(self, data):
        self.data = data.encode("utf-8")
        self.type = "QRCODE"
        self.polygon = []
        self.rect = None


def _decode_variants(image):
    """Try several contrast and scale variants to handle real-world photos."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

    variants = [gray, cv2.equalizeHist(gray), clahe.apply(gray)]
    _, otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    variants.append(otsu)

    expanded = []
    for variant in variants:
        expanded.append(variant)
        h, w = variant.shape[:2]
        if max(h, w) < 1800:
            expanded.append(cv2.resize(variant, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC))

    found = []
    seen = set()
    for variant in expanded:
        for code in decode(variant):
            data = code.data.decode("utf-8", errors="replace")
            key = (code.type, data)
            if key not in seen:
                seen.add(key)
                found.append(code)
    return found


def scan(image):
    """Return (annotated copy, [{type, data}]) for a BGR image."""
    out = image.copy()
    results = []

    codes = _decode_variants(image)

    # OpenCV provides an additional QR fallback when PyZBar misses a tilted QR code.
    qr_detector = cv2.QRCodeDetector()
    qr_text, qr_points, _ = qr_detector.detectAndDecode(image)
    if qr_text:
        already_found = any(
            code.type == "QRCODE"
            and code.data.decode("utf-8", errors="replace") == qr_text
            for code in codes
        )
        if not already_found:
            qr_code = QRFallback(qr_text)
            if qr_points is not None:
                pts = qr_points.reshape(-1, 2).astype(int)
                qr_code.polygon = [Point(int(p[0]), int(p[1])) for p in pts]
                x, y, w, h = cv2.boundingRect(pts)
                qr_code.rect = (x, y, w, h)
            codes.append(qr_code)

    for code in codes:
        data = code.data.decode("utf-8", errors="replace")
        if code.rect is not None:
            x, y, w, h = code.rect
        elif code.polygon:
            xs = [p.x for p in code.polygon]
            ys = [p.y for p in code.polygon]
            x, y, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
        else:
            x, y, w, h = 0, 0, 0, 0

        pts = [(p.x, p.y) for p in code.polygon]
        if code.type == "QRCODE" and len(pts) == 4:
            for i in range(4):
                cv2.line(out, pts[i], pts[(i + 1) % 4], ACCENT_BGR, 3)
        elif w or h:
            cv2.rectangle(out, (x, y), (x + w, y + h), ACCENT_BGR, 3)

        label = f"{code.type}: {data[:30]}"
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        top = max(y - th - 12, 0)
        if w or h:
            cv2.rectangle(out, (x, top), (x + tw + 8, top + th + 12), LABEL_BGR, -1)
            cv2.putText(out, label, (x + 4, top + th + 5), cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, (255, 255, 255), 2)
        results.append({"type": code.type, "data": data})
    return out, results

class Deduper:
    """A code counts again only after `cooldown` seconds out of view."""
    def __init__(self, cooldown=3.0):
        self.cooldown, self.seen = cooldown, {}

    def is_new(self, item):
        key, now = (item["type"], item["data"]), time.monotonic()
        last = self.seen.get(key)
        self.seen[key] = now
        return last is None or now - last > self.cooldown

def record(item):
    return {"timestamp": datetime.now().astimezone().isoformat(timespec="seconds"), **item}

def safe_cell(value):
    """Stop spreadsheet apps from running scanned text as a formula."""
    return "'" + value if value.startswith(("=", "+", "-", "@", "\t", "\r")) else value

def append_csv(row, path="scans.csv"):
    new = not Path(path).exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            writer.writeheader()
        writer.writerow({k: safe_cell(row[k]) for k in FIELDS})
