import cv2
import sys
import os

from ultralytics import YOLO
from entry_exit import check_crossing, ENTRY_LINE_Y
from zones import get_zone
from event_sender import send_event

model = YOLO("yolov8n.pt")

if len(sys.argv) < 2:
    print("Usage:")
    print("python pipeline/track_with_center.py <video_path>")
    sys.exit(1)

video_path = sys.argv[1]

camera_id = os.path.basename(
    video_path
).replace(".mp4", "")

last_zone = {}

results = model.track(
    source=video_path,
    stream=True,
    persist=True,
    vid_stride=10
)

for result in results:

    # Show detection window
    annotated_frame = result.plot()

    cv2.imshow(
        "Store Intelligence Detection",
        annotated_frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

    if result.boxes.id is None:
        continue

    ids = result.boxes.id.cpu().numpy()
    boxes = result.boxes.xyxy.cpu().numpy()

    for track_id, box in zip(ids, boxes):

        x1, y1, x2, y2 = box

        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)

        check_crossing(
            int(track_id),
            center_y
        )

        zone = get_zone(
            center_x,
            center_y
        )

        if (
            track_id not in last_zone
            or last_zone[track_id] != zone
        ):

            send_event(
                visitor_id=str(int(track_id)),
                event_type="ZONE_DWELL",
                zone=zone,
                camera_id=camera_id
            )

            last_zone[track_id] = zone

        print(
            f"[{camera_id}] "
            f"ID={int(track_id)} "
            f"Center=({center_x},{center_y}) "
            f"Zone={zone} "
            f"Line={ENTRY_LINE_Y}"
        )

cv2.destroyAllWindows()