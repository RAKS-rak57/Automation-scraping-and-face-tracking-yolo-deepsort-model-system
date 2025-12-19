import cv2
from vision.face_detector import FaceDetector
from vision.face_tracker import FaceTracker
from pathlib import Path
from scraper.video_scraper import VideoScraper


# -------- CONFIG --------
VIDEO_URL = "https://archive.org/download/ElephantsDream/ed_1024_512kb.mp4"

scraper = VideoScraper()
INPUT_VIDEO = scraper.download_video(VIDEO_URL)

OUTPUT_VIDEO = "data/processed_videos/output.mp4"
# ------------------------

cap = cv2.VideoCapture(INPUT_VIDEO)
assert cap.isOpened(), "Error: Could not open input video."

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

out = cv2.VideoWriter(
    OUTPUT_VIDEO,
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (width, height)
)

detector = FaceDetector()
tracker = FaceTracker()

print("[INFO] Processing video... Press Q to stop.")

frame_count = 0
REDETECT_INTERVAL = 15  # every 15 frames
lost_frames = 0
MAX_LOST_FRAMES = 10

last_bbox = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1
    bbox = None

    # 1️⃣ Try tracking
    if tracker.initialized:
        bbox = tracker.update(frame)

    if bbox is None:
        lost_frames += 1
    else:
        lost_frames = 0

    # 2️⃣ If tracker lost for too long → reset
    if lost_frames > MAX_LOST_FRAMES:
        tracker.initialized = False
        lost_frames = 0

    # 3️⃣ Periodic re-detection (soft, not destructive)
    if frame_count % REDETECT_INTERVAL == 0 or not tracker.initialized:
        detected_bbox = detector.detect(frame)

        if detected_bbox:
            tracker.init(frame, detected_bbox)
            bbox = detected_bbox
            lost_frames = 0

    # 4️⃣ Sanity check (relaxed)
    if bbox and last_bbox:
        _, _, w1, h1 = last_bbox
        _, _, w2, h2 = bbox
        size_change = abs((w2 * h2) - (w1 * h1)) / (w1 * h1)

        if size_change > 1.2:
            bbox = last_bbox  # fallback instead of kill

    # 5️⃣ Draw
    if bbox:
        last_bbox = bbox
        x, y, w, h = map(int, bbox)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, "Face Locked", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

        out.write(frame)
        cv2.imshow("Improved Face Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
out.release()
cv2.destroyAllWindows()

print("[INFO] Video processing complete.")
print(f"[INFO] Saved to {OUTPUT_VIDEO}")
