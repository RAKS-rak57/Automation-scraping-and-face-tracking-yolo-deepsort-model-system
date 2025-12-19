import cv2
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort
from scraper.archive_search import search_archive_video
from scraper.video_fetcher import download_video
import argparse

parser = argparse.ArgumentParser(description="Face Tracking Pipeline")
parser.add_argument(
    "--mode",
    choices=["auto", "fallback"],
    default="auto",
    help="auto = keyword scraping, fallback = default video"
)
args = parser.parse_args()
 
# Load YOLOv8 face model
model = YOLO("models/yolov8n-face.pt")  # auto-downloads if not present

# Initialize DeepSORT
tracker = DeepSort(
    max_age=30,
    n_init=3,
    max_iou_distance=0.7
)

KEYWORD = "close up face interview"
INPUT_VIDEO = "data/raw_videos/auto_downloaded.mp4"
FALLBACK_VIDEO_URL = "https://archive.org/download/ElephantsDream/ed_1024_512kb.mp4"
OUTPUT_VIDEO = "data/processed_videos/yolo_deepsort_output.mp4"



STREAM_URL = "https://example.com/live_stream.m3u8"
if args.mode == "fallback":
    print("[INFO] Fallback mode selected")
    download_video(FALLBACK_VIDEO_URL, INPUT_VIDEO)

else:
    print("[INFO] Auto mode selected (keyword scraping)")
    try:
        video_url = search_archive_video(KEYWORD)
        print("[INFO] Found video:", video_url)

        download_video(video_url, INPUT_VIDEO, max_size_mb=150)

    except Exception as e:
        print("[WARN] Auto scraping failed:", e)
        print("[INFO] Switching to fallback video")

        download_video(FALLBACK_VIDEO_URL, INPUT_VIDEO)
    
cap = cv2.VideoCapture(INPUT_VIDEO)

if not cap.isOpened():
    print("[WARN] Live stream failed, using fallback video")
    cap = cv2.VideoCapture(FALLBACK_VIDEO_URL)

out = None  # IMPORTANT

OUTPUT_VIDEO = "data/processed_videos/yolo_deepsort_output.mp4"


print("[INFO] Running YOLOv8 + DeepSORT...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # ✅ Initialize VideoWriter AFTER first frame
    if out is None:
        height, width = frame.shape[:2]
        fps = cap.get(cv2.CAP_PROP_FPS)
        if fps <= 0:
            fps = 25

        out = cv2.VideoWriter(
            OUTPUT_VIDEO,
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps,
            (width, height)
        )

    results = model(frame, conf=0.4, verbose=False)

    detections = []

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            conf = float(box.conf[0])

            bbox = [
                int(x1),
                int(y1),
                int(x2 - x1),
                int(y2 - y1)
            ]

            detections.append((bbox, conf, "face"))


    tracks = tracker.update_tracks(detections, frame=frame)

    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        l, t, w, h = map(int, track.to_ltrb())

        cv2.rectangle(frame, (l, t), (l+w, t+h), (255, 0, 0), 2)
        cv2.putText(
            frame,
            f"Face ID {track_id}",
            (l, t-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255,0,0),
            2
        )

    out.write(frame)
    cv2.imshow("YOLOv8 + DeepSORT", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
if out:
    out.release()
cv2.destroyAllWindows()

print("[INFO] Saved:", OUTPUT_VIDEO)
