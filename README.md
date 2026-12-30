# 📷 Barcode & QR Code Scanner

A web-based **Barcode and QR Code Scanner** built using Python, OpenCV, Pyzbar, and Streamlit. Upload an image or use your webcam to detect and decode QR codes and barcodes, view the extracted information, and maintain a scan history.

\<p align="center">   \<a href="[https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/](https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/)">     🚀 \*\*Try the Live Application\*\*   \</a> \</p>

---

## 🌐 Live Demo

[**Launch Barcode & QR Code Scanner**](https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/)

Try the deployed application directly in your browser.

---

## ✨ Features

- **Image-Based Scanning:** Upload an image containing a QR code or barcode.
- **QR Code Detection:** Detect and decode QR codes from images.
- **Barcode Recognition:** Identify and decode supported 1D barcode formats.
- **Real-Time Scanning:** Scan codes using a webcam.
- **Visual Detection:** Highlight detected codes with bounding boxes.
- **Decoded Information:** Display the extracted data and barcode format.
- **Duplicate Prevention:** Avoid repeatedly recording the same scanned code.
- **Scan History:** Maintain a record of scanned information.
- **CSV Export:** Download scan records for future reference.

---

## 🛠️ Technology Stack

| Technology                | Purpose                                 |
| ------------------------- | --------------------------------------- |
| Python                    | Core programming language               |
| OpenCV                    | Image processing and webcam handling    |
| Pyzbar                    | Barcode and QR code decoding            |
| ZBar                      | Barcode scanning library used by Pyzbar |
| Streamlit                 | Interactive web application interface   |
| Pandas                    | Data handling and CSV operations        |
| Git                       | Version control                         |
| GitHub                    | Source code management                  |
| Streamlit Community Cloud | Application deployment                  |

---

## ⚙️ How It Works

The application follows a simple scanning workflow:

1. **Input:** Upload an image or access the webcam.
2. **Image Processing:** OpenCV processes the input.
3. **Detection:** Pyzbar uses the ZBar library to detect supported QR codes and barcodes.
4. **Decoding:** The encoded information is extracted.
5. **Visualization:** Detected codes are highlighted using bounding boxes.
6. **Results:** The decoded content and barcode type are displayed.
7. **Storage:** Scan details are maintained in the scan history.
8. **Export:** Users can download scan records as a CSV file.

---

## 🚀 Getting Started

Follow these instructions to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/barcode_scanner.git
```

### 2. Navigate to the Project Directory

```bash
cd barcode_scanner
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Depending on your operating system, the ZBar system library may also need to be installed for Pyzbar.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open locally in your browser.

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
└── [Other project modules and assets]
```

*The structure above is a reference; update it to match the actual files in your repository.*

---

## ☁️ Deployment

This application is deployed using **Streamlit Community Cloud**.

Deployment workflow:

1. Push the project source code to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub account.
4. Select the `barcode_scanner` repository.
5. Select the application entry point (`app.py`).
6. Configure the required dependencies.
7. Deploy the application.

**Live Application:**
[https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/](https://barcodescanner-q3errl8maxavbxjenfezbg.streamlit.app/)

---

## 🎯 Learning Outcomes

Through this project, I explored:

- Image processing fundamentals using OpenCV.
- QR code and barcode detection and decoding.
- Real-time webcam processing.
- Integrating Python libraries into a web application.
- Building interactive interfaces with Streamlit.
- Managing project dependencies and virtual environments.
- Version control using Git and GitHub.
- Deploying Python applications using Streamlit Community Cloud.

---

## 🔮 Future Improvements

- Support for additional barcode formats.
- Database integration for persistent scan history.
- Export scan reports in additional formats.
- Improved scanning performance and error handling.
- Mobile-friendly user interface.

---

## 👩‍💻 Author

**KAVINYA RAJKUMAR**

BE Computer Science and Engineering Student | Python | Computer Vision

- GitHub: [https://github.com/YOUR_USERNAME](https://github.com/YOUR_USERNAME)

---

## 📄 License

This project is open-source and available under the MIT License. See the `LICENSE` file for details.
