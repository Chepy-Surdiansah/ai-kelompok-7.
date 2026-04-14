# model/yolo_model.py

from ultralytics import YOLO

model = YOLO("yolov8n.pt")


def detect_food(frame):

    results = model(frame)

    detections = []

    for r in results:

        boxes = r.boxes

        for box in boxes:

            cls_id = int(box.cls[0])
            name = model.names[cls_id]

            conf = float(box.conf[0])

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            detections.append({
                "name": name,
                "confidence": conf,
                "box": [x1, y1, x2, y2]
            })

    return detections