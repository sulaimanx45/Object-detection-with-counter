from models.detection import YoloDetect
import cv2

class FrameProcessor:
    def __init__(self, model_path, line_y, line_x_start, line_x_end):
        self.detector = YoloDetect(model_path)
        self.line_y = line_y
        self.line_x_start = line_x_start
        self.line_x_end = line_x_end
        self.count = 0
    
    def process_frame(self, frame):
        results = self.detector.model.track(frame)
        r=results[0]
        boxes=r.boxes
        for box in boxes:
            x1,y1,x2,y2=map(int,box.xyxy[0])
            conf=box.conf[0]
            if conf<0.3:
                continue
            cls=int(box.cls[0])
            cls_name=self.detector.model.names[cls]
            if cls_name !='car':
                continue
            if self.line_y-4<y2<self.line_y and self.line_x_start-10<x2<self.line_x_end+20:
                self.count+=1
            cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
            cv2.putText(frame,f"{cls_name} {conf:.2f} ",(x1,y1-10),cv2.FONT_HERSHEY_SIMPLEX,0.9,(36,255,12),2)
        
        cv2.line(frame,(self.line_x_start,self.line_y),(self.line_x_end,self.line_y),(255,0,0),2)
        cv2.putText(frame,f"Count: {self.count}",(50,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)
        return frame
    