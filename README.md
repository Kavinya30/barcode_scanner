# 📷 Barcode & QR Code Scanner

### A Python-powered web application for intelligent barcode and QR code detection.

Scan QR codes and barcodes from uploaded images or through a webcam. Decode information, identify barcode formats, view scan results, and export scan history — all through a simple interactive interface.

<p align="center">
  <a href="https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/">
    <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" alt="Open in Streamlit">
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Status-Deployed-success">
</p>

---

## 🌐 Live Application

**[🚀 Launch Barcode & QR Code Scanner](https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/)**

Try the application directly in your browser without installing anything.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🖼️ Image Scanning | Upload images containing QR codes or barcodes. |
| 🔍 QR Code Detection | Detect and decode QR codes. |
| 📦 Barcode Recognition | Identify and decode supported 1D barcode formats. |
| 📹 Webcam Scanning | Scan codes using a live camera feed. |
| 🟩 Visual Detection | Highlight detected codes with bounding boxes. |
| 📄 Data Extraction | Display decoded content and barcode type. |
| ♻️ Duplicate Prevention | Prevent repeated scans from being recorded unnecessarily. |
| 📊 Scan History | Maintain a history of scanned information. |
| 📥 CSV Export | Download scan records for future use. |

---

## 🛠️ Tech Stack

| Technology | Role |
|---|---|
| **Python** | Core programming language |
| **OpenCV** | Image processing and webcam handling |
| **Pyzbar** | QR code and barcode decoding |
| **ZBar** | Underlying barcode decoding library |
| **Streamlit** | Interactive web application interface |
| **Pandas** | Data handling and CSV operations |
| **Git & GitHub** | Version control and source code hosting |
| **Streamlit Community Cloud** | Application deployment |

---

## ⚙️ How It Works

The application follows this processing pipeline:

```text
Image Upload / Webcam Input
          ↓
     OpenCV Processing
          ↓
   Pyzbar + ZBar Detection
          ↓
     Data Decoding
          ↓
  Barcode Type Identification
          ↓
   Bounding Box Visualization
          ↓
     Display Scan Results
          ↓
      Scan History
          ↓
        CSV Export
```

### Processing Workflow

1. **Input:** The user uploads an image or uses a webcam.
2. **Image Processing:** OpenCV reads and processes the image or video frame.
3. **Detection:** Pyzbar uses ZBar to detect supported barcodes and QR codes.
4. **Decoding:** The encoded information is extracted.
5. **Visualization:** Bounding boxes highlight detected codes.
6. **Results:** The decoded data and barcode format are displayed.
7. **History:** Scan records are maintained.
8. **Export:** Users can download scan records in CSV format.

---

## 🚀 Run Locally

Want to run the project on your computer? Follow these steps.

### Prerequisites

- Python 3.x
- Visual Studio Code (recommended)
- Git
- ZBar system library (required by Pyzbar on supported platforms)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/barcode_scanner.git
```

### 2. Navigate to the Project

```bash
cd barcode_scanner
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Install the ZBar system library if it is not already available.

**Ubuntu / Debian**

```bash
sudo apt-get install libzbar0
```

**macOS**

```bash
brew install zbar
```

### 5. Start the Application

```bash
streamlit run app.py
```

The application will start locally and open in your browser.

---

## 📁 Project Structure

```text
barcode_scanner/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── Other project modules and assets
```

*Update this structure to reflect the actual files in the repository.*

---

## ☁️ Deployment

The application is hosted using **Streamlit Community Cloud** and connected to the GitHub repository.

**Deployment process:**

1. Develop the application locally using VS Code.
2. Track and commit changes using Git.
3. Push the source code to GitHub.
4. Connect the GitHub repository to Streamlit Community Cloud.
5. Configure the application entry point and dependencies.
6. Deploy and access the application through its public URL.

🔗 **Live URL:** https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/

---

## 🎓 Key Learning Outcomes

Building this project helped me explore:

- Image processing and computer vision fundamentals.
- QR code and barcode detection and decoding.
- Real-time webcam frame processing.
- Integrating Python libraries into a web application.
- Building interactive applications using Streamlit.
- Managing dependencies with Python virtual environments.
- Version control and GitHub workflows.
- Deploying Python applications to the cloud.

---

## 🔮 Future Enhancements

- Add support for more barcode formats.
- Integrate a database for persistent scan history.
- Generate downloadable scan reports.
- Improve error handling and scanning performance.
- Enhance the interface for mobile devices.

---

## 👩‍💻 Author

**Kavinya Rajkumar**

BE Computer Science and Engineering Student

Interested in Python, Computer Vision, AI and Software Development.

- **GitHub:** [YOUR_GITHUB_PROFILE](https://github.com/YOUR_USERNAME)
- **Project Repository:** [barcode_scanner](https://github.com/YOUR_USERNAME/barcode_scanner)
- **Live Application:** [Try it here](https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/)

---

## 📄 License

This project is intended to be open-source. Add an MIT `LICENSE` file to the repository if you choose to distribute it under the MIT License.
