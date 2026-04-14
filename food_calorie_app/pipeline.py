# ============================================================
# PIPELINE FOOD DETECTION (FOOD ONLY)
# ============================================================

import cv2
from model.yolo_model import detect_food
from utils.calorie_db import get_calorie, calorie_database


def streamlit_detection_pipeline(frame):

    detections = detect_food(frame)

    total_calorie = 0
    food_detections = []

    for det in detections:

        name = det["name"].lower()
        conf = det["confidence"]
        x1, y1, x2, y2 = det["box"]

        # 🔥 FILTER: hanya makanan dari database
        if name not in calorie_database:
            continue

        calorie = get_calorie(name)

        total_calorie += calorie

        food_detections.append(det)

        # box hijau
        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            3
        )

        # label
        label = f"{name} {conf*100:.0f}% | {calorie} cal"

        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    # total calorie

    return frame, food_detections