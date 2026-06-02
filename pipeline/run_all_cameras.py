import subprocess

cameras = [
    "CAM 1.mp4",
    "CAM 2.mp4",
    "CAM 3.mp4",
    "CAM 4.mp4",
    "CAM 5.mp4"
]

for cam in cameras:
    subprocess.Popen([
        "python",
        "pipeline/track_with_center.py",
        f"data/CCTV Footage/{cam}"
    ])

print("All cameras started")