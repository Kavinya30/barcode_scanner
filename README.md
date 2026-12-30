# Barcode Scanner
QR and 1D barcode scanner built with Python, OpenCV, ZBar/Pyzbar and Streamlit.

**Live demo:** add your link here

## Features
Image upload, live camera, photo capture, bounding boxes, type detection, duplicate prevention, timestamped history, CSV download.

## Setup in VS Code
1. Install Python 3.12, Git and VS Code (with the Python extension). Open this folder.
2. Install ZBar. Windows: included with pyzbar (if you see a DLL error, install the [Visual C++ 2013 Redistributable](https://www.microsoft.com/en-us/download/details.aspx?id=40784)). macOS: `brew install zbar`. Ubuntu: `sudo apt install libzbar0`.
3. In the terminal:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows PowerShell
source .venv/bin/activate       # macOS/Linux
pip install -r requirements-local.txt
streamlit run app.py            # web app
python webcam.py                # desktop scanner, saves scans.csv
```
If PowerShell blocks activation: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

## How it works
| Function | Purpose |
|---|---|
| `cv2.imdecode` | Turns uploaded bytes into a pixel array (BGR order) |
| `cv2.cvtColor` | Converts to grayscale, since decoding uses light/dark contrast |
| `pyzbar.decode` | Finds codes; returns type, data, rectangle and corner points |
| `cv2.line`, `rectangle`, `putText` | Draw boxes and labels |
| `cv2.VideoCapture`, `read` | Read desktop webcam frames |
| `webrtc_streamer` | Sends the visitor's browser camera to Python (`VideoCapture` would open the server's camera) |
| `Deduper` | Ignores a code until it has been out of view for 3 seconds |

Files: `scanner.py` (core), `webcam.py` (desktop), `app.py` (web), `make_samples.py` (test images).

## Git and GitHub
Create an empty public repository on GitHub, then:
```bash
git init
git add .
git commit -m "Add barcode and QR scanner"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/barcode-scanner.git
git push -u origin main
```

## Deploy
On [share.streamlit.io](https://share.streamlit.io): sign in with GitHub, create an app, pick this repo, branch `main`, file `app.py`, Python 3.12 under Advanced settings. `requirements.txt` installs Python packages; `packages.txt` installs ZBar.

Live video can fail on some networks because STUN alone cannot get through every firewall. A TURN server fixes this (see the streamlit-webrtc README); keep its credentials in Streamlit secrets.

## Test checklist
- [ ] Each image in `samples/` decodes
- [ ] A printed product barcode scans by webcam
- [ ] Holding a code still saves it once
- [ ] CSV downloads and opens
- [ ] Live link works on a phone

## Troubleshooting
- `Unable to find zbar shared library`: see setup step 2.
- `cv2.imshow` not implemented: uninstall `opencv-python-headless`, then reinstall `opencv-python`.
- Blurry barcode: fill more of the frame, add light, avoid glare.

## Screenshots
Save yours in `screenshots/` and add: `![Home](screenshots/home.png)`

## Privacy
Web history lasts only for your browser session. Don't open unknown links from scanned codes.
