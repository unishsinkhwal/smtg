import cv2
from ultralytics import YOLO
import time

# === CONFIGURATION ===
VIDEO_URL = "http://192.168.1.72:8080/video?dummy=param.mjpg"   
MODEL_PATH = "yolo11n.pt"                       
CONF_THRESHOLD = 0.25                            
FRAME_SKIP = 2                                  
TARGET_SIZE = (640, 640)                       
TARGET_FPS = 30                                 

# === INITIALIZE ===
model = YOLO(MODEL_PATH)
cap = cv2.VideoCapture(VIDEO_URL)
frame_count = 0
last_time = time.time()
last_annotated = None

if not cap.isOpened():
    raise RuntimeError(f"Cannot open video stream: {VIDEO_URL}")

print("Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        cap.release()
        time.sleep(1)
        cap = cv2.VideoCapture(VIDEO_URL)
        continue

    frame_count += 1
    now = time.time()

    # Decide when to run detection
    run_detection = ((frame_count % FRAME_SKIP == 0) and(now - last_time >= 1 / TARGET_FPS))

    if run_detection:
        last_time = now
        resized = cv2.resize(frame, TARGET_SIZE)
        results = model(resized,conf=CONF_THRESHOLD,classes=[0])
        res = results[0] if not isinstance(results, list) else results[0]

        if res.boxes and len(res.boxes) > 0:
            print(f"Detections:, {len(res.boxes)}")
            
        last_annotated = res.plot()
        cv2.imshow("YOLOv11 Live Detection", last_annotated)
    else:
            # Show last detection frame if available
            if last_annotated is not None:
                cv2.imshow("YOLOv11 Live Detection", last_annotated)
            else:
                cv2.imshow("YOLOv11 Live Detection", frame)
    
    if (cv2.waitKey(1) & 0xFF == ord("q")) or cv2.getWindowProperty("YOLOv11 Live Detection", cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()
