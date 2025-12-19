import cv2
from vision.face_detector import FaceDetector
from vision.face_tracker import FaceTracker

cap = cv2.VideoCapture(0)
detector = FaceDetector()
tracker = FaceTracker()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    bbox = None

    if tracker.initialized:
        bbox = tracker.update(frame)
        if bbox is None:
            tracker.initialized = False  # tracking lost

    if not tracker.initialized:
        bbox = detector.detect(frame)
        if bbox:
            tracker.init(frame, bbox)

    if bbox:
        x, y, w, h = map(int, bbox)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 255), 2)
        cv2.putText(frame, "Hybrid Tracking", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,255), 2)

    cv2.imshow("Hybrid Face Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
