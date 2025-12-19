import cv2
import mediapipe as mp

class FaceDetector:
    def __init__(self):
        self.face_detection = mp.solutions.face_detection.FaceDetection(
            model_selection=1,
            min_detection_confidence=0.7
        )

    def detect(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_detection.process(rgb)

        if results.detections:
            h, w, _ = frame.shape
            box = results.detections[0].location_data.relative_bounding_box
            return (
                int(box.xmin * w),
                int(box.ymin * h),
                int(box.width * w),
                int(box.height * h)
            )
        return None
