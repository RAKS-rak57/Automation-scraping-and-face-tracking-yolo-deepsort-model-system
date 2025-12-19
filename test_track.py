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

    if not tracker.initialized:
        bbox = detector.detect(frame)
        if bbox:
            tracker.init(frame, bbox)
    else:
        bbox = tracker.update(frame)

    if bbox:
        x, y, w, h = map(int, bbox)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(frame, "Tracking Face", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,0,0), 2)

    cv2.imshow("Face Tracking Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
