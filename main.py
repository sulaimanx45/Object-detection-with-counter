from ultralytics import YOLO
import cv2
class Detection:
    def __init__(self, model_path):
        self.model = YOLO(model_path)
        self.count=0
        self.t_ids=set()

    def process_frame(self, frame):
        results = self.model.track(frame)
        r=results[0]
        boxes=r.boxes
        for box in boxes:
            x1,y1,x2,y2=map(int,box.xyxy[0])
            conf=box.conf[0]
            if conf<0.3:
                continue
            cls=int(box.cls[0])
            cls_name=self.model.names[cls]
            if cls_name !='car':
                continue
            if 550<y2<610 and x1>500:
                track_id = int(box.id[0])
                if track_id not in self.t_ids:
                    self.t_ids.add(track_id)
                    self.count+=1
    
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
                cv2.putText(frame,f"{cls_name} {conf:.2f} {track_id}",(x1,y1-10),cv2.FONT_HERSHEY_SIMPLEX,0.9,(36,255,12),2)
        
        cv2.line(frame,(700,600),(1200,600),(255,0,0),2)
        cv2.putText(frame,f"Count: {self.count}",(50,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)
        return frame
    
    def video_detect(self, video_path):
        capture = cv2.VideoCapture(video_path)
        out = cv2.VideoWriter('output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (1200, 600))
        while True:
            ret, frame = capture.read()
            if not ret:  
                break
            processed_frame = self.process_frame(frame)
            resized_frame = cv2.resize(processed_frame, (1200, 600))
            out.write(resized_frame)
            cv2.imshow("Video", resized_frame)
            if cv2.waitKey(1) & 0xFF == ord('e'):
                break
        capture.release()
        out.release()
        cv2.destroyAllWindows()

dt=Detection("yolo11n.pt")
dt.video_detect("test.mp4")