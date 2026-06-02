from ultralytics import YOLO
print("Loading YOLO...")

model=YOLO("yolov8n.pt")

print("Starting Tracking...")
results=model.track(
    source="data/CCTV Footage/CAM 3.mp4",
    save=True,
    persist=True
)

print("Tracking complete")
