# pipeline/detect.py

from ultralytics import YOLO

print("Loading YOLO...")

model = YOLO("yolov8n.pt")

print("Model loaded successfully")