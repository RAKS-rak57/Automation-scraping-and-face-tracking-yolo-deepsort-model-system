import cv2
from vision.face_detector import FaceDetector

cap = cv2.VideoCapture(0)  # webcam
detector = FaceDetector()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    bbox = detector.detect(frame)
    if bbox:
        x, y, w, h = bbox
        cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

    cv2.imshow("Face Detection Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
