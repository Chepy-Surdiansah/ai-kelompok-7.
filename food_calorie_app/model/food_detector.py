# ============================================================
# FOOD DETECTOR USING 8 FOOD MODEL
# ============================================================

from ultralytics import YOLO
import cv2

# load model food
model = YOLO("yolov8n.pt")


def detect_food(frame):

    results = model(frame)

    detections = []

    for r in results:

        for box in r.boxes:

            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            name = model.names[cls_id]

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            detections.append({
                "name": name,
                "confidence": conf,
                "box": (x1, y1, x2, y2)
            })

    return detections


def draw_detection(frame, detections):

    for det in detections:

        name = det["name"]
        conf = det["confidence"]
        x1, y1, x2, y2 = det["box"]

        label = f"{name} {conf*100:.1f}%"

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

        cv2.putText(
            frame,
            label,
            (x1, y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

    return frame