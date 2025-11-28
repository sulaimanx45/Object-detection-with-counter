from ultralytics import YOLO
from ultralytics import solutions
import cv2

class Detection:

    def __init__(self, model_path):
        self.line_points = [(200, 500), (700, 500)]
        self.counter = solutions.ObjectCounter(
            model=model_path,
            show=True,
            show_in=False,
            region=self.line_points,
            classes=[2],
            conf=0.5,
            line_width=1,
        )

    def video_detect(self, video_path):
        capture = cv2.VideoCapture(video_path)
        while True:
            ret, frame = capture.read()
            if not ret:  
                break
            results=self.counter(frame)
            annotated_frame=results.plot_im
            
            cv2.imshow("Video", annotated_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        capture.release()
        cv2.destroyAllWindows()
    
dt=Detection("yolo11n.pt")
dt.video_detect("test.mp4")
