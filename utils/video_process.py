from .frame_process import FrameProcessor
import cv2

class VideoProcessor:
    def __init__(self,model_path, line_y, line_x_start, line_x_end):
        self.frame_processor = FrameProcessor(model_path, line_y=line_y, line_x_start=line_x_start,line_x_end=line_x_end)
    
    def video_detect(self,video_path):
        capture = cv2.VideoCapture(video_path)
        out = cv2.VideoWriter('output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (1200, 600))
        while True:
            ret, frame = capture.read()
            if not ret:  
                break
            processed_frame = self.frame_processor.process_frame(frame)
            resized_frame = cv2.resize(processed_frame, (1200, 600))
            out.write(resized_frame)
            cv2.imshow("Video", resized_frame)
            if cv2.waitKey(1) & 0xFF == ord('e'):
                break
        capture.release()
        out.release()
        cv2.destroyAllWindows()
