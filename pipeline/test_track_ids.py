from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.track(
    source="data/CCTV Footage/CAM 3.mp4",
    stream=True,
    persist=True
)

for result in results:

    if result.boxes.id is not None:

        ids = result.boxes.id.cpu().numpy()

        print("Track IDs:", ids)