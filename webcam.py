"""Desktop webcam scanner. Press q to quit."""
import cv2
from scanner import scan, record, append_csv, Deduper

def main():
    camera = cv2.VideoCapture(0)  # 0 = default camera; try 1 for external
    if not camera.isOpened():
        raise SystemExit("Camera not found or blocked. Check permissions.")
    dedupe = Deduper()
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                break
            frame, results = scan(frame)
            for item in results:
                if dedupe.is_new(item):
                    row = record(item)
                    append_csv(row)
                    print(row)
            cv2.imshow("Scanner (q to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
