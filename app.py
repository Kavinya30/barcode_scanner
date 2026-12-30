import queue
import av
import cv2
import numpy as np
import pandas as pd
import streamlit as st
from streamlit_webrtc import webrtc_streamer
from scanner import scan, record, safe_cell, Deduper, FIELDS

st.set_page_config(page_title="Barcode Scanner", page_icon=":material/qr_code_scanner:", layout="wide")

st.markdown("""
<style>
.hero{padding:1.6rem 1.8rem;border-radius:18px;border:1px solid #4b5563;
 background:linear-gradient(135deg,#172554 0%,#1e3a8a 55%,#0f766e 100%)}
.hero h1{margin:0;color:#ffffff;font-size:2.35rem}
.hero p{margin:.35rem 0 0;color:#dbeafe}
</style>
<div class="hero">
<h1>Barcode Scanner</h1>
<p>Upload an image or scan from your camera to detect QR codes and barcodes.</p>
</div>
""", unsafe_allow_html=True)

state = st.session_state
state.setdefault("history", [])
state.setdefault("dedupe", Deduper())
state.setdefault("found", queue.Queue())


def save(items):
    for item in items:
        if state.dedupe.is_new(item):
            state.history.append(record(item))
            st.toast(f"Saved {item['type']}")


def show(file):
    image = cv2.imdecode(np.frombuffer(file.getvalue(), np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        st.error("This file could not be read. Upload a clear PNG, JPG, JPEG, BMP, or WebP image.")
        return

    out, results = scan(image)
    st.image(out, channels="BGR", width="stretch", caption="Detected barcode regions are highlighted")

    if not results:
        st.warning(
            "No QR code or barcode was detected in this image.",
            icon=":material/warning:",
        )
        st.caption("Use a well-lit, in-focus image. Fill the frame with the code and keep a white border around it.")
        return

    st.success(f"Detected {len(results)} code{'s' if len(results) != 1 else ''}", icon=":material/check_circle:")
    for index, item in enumerate(results, start=1):
        with st.container(border=True):
            st.caption(f"Code {index} · {item['type']}")
            st.code(item["data"], language=None, wrap_lines=True)
    save(results)


upload, live, snap, history = st.tabs([
    "Upload image", "Live camera", "Take a photo", "History"
])

with upload:
    file = st.file_uploader(
        "Choose an image",
        type=["png", "jpg", "jpeg", "bmp", "webp"],
        key="image_upload",
    )
    if file:
        show(file)

found = state.found


def on_frame(frame):
    out, results = scan(frame.to_ndarray(format="bgr24"))
    for result in results:
        found.put(result)
    return av.VideoFrame.from_ndarray(out, format="bgr24")


with live:
    st.caption("Press Start and allow camera access. If it does not connect, use Take a photo.")
    webrtc_streamer(
        key="live",
        video_frame_callback=on_frame,
        media_stream_constraints={"video": True, "audio": False},
        rtc_configuration={"iceServers": [{"urls": "stun:stun.l.google.com:19302"}]},
    )

    @st.fragment(run_every=1)
    def collect():
        while not found.empty():
            save([found.get()])
        if state.history:
            last = state.history[-1]
            st.write(f"Latest scan: {last['type']}")
            st.code(last["data"], language=None, wrap_lines=True)
    collect()

with snap:
    photo = st.camera_input("Take a photo of the code", key="camera_photo")
    if photo:
        show(photo)

with history:
    @st.fragment(run_every=2)
    def table():
        if not state.history:
            st.info("No scans yet. Upload an image or start the camera.")
            return
        df = pd.DataFrame(state.history, columns=FIELDS)
        st.dataframe(df, width="stretch", hide_index=True)
        csv = df.assign(data=df["data"].map(safe_cell)).to_csv(index=False)
        st.download_button("Download CSV", csv, "scan_history.csv", "text/csv", width="stretch")
        if st.button("Clear history", icon=":material/delete:", width="stretch"):
            state.history.clear()
            st.rerun()
    table()
