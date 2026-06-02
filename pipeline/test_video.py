from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.predict(
    source="data/CCTV Footage/CAM 3.mp4",
    save=True,
    classes=[0]
)

print("Detection complete")