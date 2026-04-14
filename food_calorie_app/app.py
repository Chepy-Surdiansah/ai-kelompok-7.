import streamlit as st
import cv2
import numpy as np
import time
from pipeline import streamlit_detection_pipeline
from PIL import Image
from utils.calorie_db import get_calorie

st.set_page_config(
    page_title="Food Calorie Detection",
    page_icon="🍎",
    layout="wide"
)

st.title("🍎 Food Calorie Detection System")
st.write("Upload gambar atau gunakan webcam")

if "camera_active" not in st.session_state:
    st.session_state.camera_active = False

st.sidebar.title("Menu")

menu = st.sidebar.radio(
    "Pilih Mode",
    ["Upload Gambar", "Webcam"]
)

# ============================================================
# MODE 1: UPLOAD GAMBAR
# ============================================================

if menu == "Upload Gambar":

    uploaded_file = st.file_uploader(
        "Upload gambar makanan",
        type=["jpg", "png", "jpeg"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)
        image = np.array(image)

        max_width = 400
        h, w = image.shape[:2]

        if w > max_width:
            scale = max_width / w
            new_w = int(w * scale)
            new_h = int(h * scale)

            image = cv2.resize(
                image,
                (new_w, new_h),
                interpolation=cv2.INTER_AREA
            )

        st.image(image, caption="Gambar Upload", width=400)

        if st.button("Deteksi Kalori"):

            result_img, detections = streamlit_detection_pipeline(image)

            st.image(result_img, caption="Hasil Deteksi", width=400)

            if detections:
                st.success(f"{len(detections)} makanan terdeteksi")
            else:
                st.warning("Tidak ada makanan terdeteksi")


# ============================================================
# MODE 2: WEBCAM
# ============================================================

elif menu == "Webcam":

    st.subheader("📷 Live Food Detection")

    col1, col2 = st.columns(2)

    if col1.button("▶ Start Camera"):
        st.session_state.camera_active = True

    if col2.button("⏹ Stop Camera"):
        st.session_state.camera_active = False


    cam_col, info_col = st.columns([2,1])

    frame_placeholder = cam_col.empty()
    food_placeholder = info_col.empty()
    calorie_placeholder = info_col.empty()


    if st.session_state.camera_active:

        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        if not cap.isOpened():
            st.error("Webcam tidak dapat dibuka")

        while st.session_state.camera_active:

            ret, frame = cap.read()

            if not ret:
                st.warning("Tidak dapat membaca kamera")
                break

            # mirror kamera
            frame = cv2.flip(frame,1)

            # resize agar ringan
            frame = cv2.resize(frame,(640,480))

            # deteksi makanan
            result_img, detections = streamlit_detection_pipeline(frame)

            # tampilkan webcam
            frame_placeholder.image(
                result_img,
                channels="BGR",
                use_container_width=True
            )

            foods = []
            total_calorie = 0

            for det in detections:

                name = det["name"]
                cal = get_calorie(name)

                foods.append(name)
                total_calorie += cal


            # tampilkan makanan di panel kanan
            if foods:

                food_placeholder.markdown(
                    "### 🍽 Makanan Terdeteksi\n" +
                    "\n".join([f"- {f}" for f in foods])
                )

            else:

                food_placeholder.markdown(
                    "### 🍽 Makanan Terdeteksi\nTidak ada"
                )


            calorie_placeholder.metric(
                "🔥 Total Kalori",
                f"{total_calorie} cal"
            )

            # delay kecil agar CPU tidak penuh
            time.sleep(0.03)

        cap.release()

        # refresh frame
        #time.sleep(0.03)
        #st.rerun()

        #py -m streamlit run app.py